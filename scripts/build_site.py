#!/usr/bin/env python3
"""Static site generator for the LV Capucines Mini 'Quietly Unmistakable' microsite.

Pure Python 3 stdlib — compiles data/*.json, docs/*.md, assets/images/*, and site/*
into a self-contained static website inside dist/.
"""

from __future__ import annotations

import html
import json
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DIST = ROOT / "dist"


def load_json(name: str) -> dict:
    with (ROOT / "data" / name).open("r", encoding="utf-8") as fh:
        return json.load(fh)


def inline_md(text: str) -> str:
    """Convert minimal inline Markdown (bold, italic, code, links) safely."""
    escaped = html.escape(text, quote=False)
    # Links [label](url)
    escaped = re.sub(
        r"\[([^\]]+)\]\(([^)]+)\)",
        lambda m: f'<a href="{html.escape(m.group(2), quote=True)}" target="_blank" rel="noopener">{m.group(1)}</a>',
        escaped,
    )
    # Inline code
    escaped = re.sub(r"`([^`]+)`", r"<code>\1</code>", escaped)
    # Bold then italic
    escaped = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", escaped)
    escaped = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"<em>\1</em>", escaped)
    return escaped


def md_to_html(md_text: str) -> str:
    """Lightweight Markdown-to-HTML converter supporting headings, tables, lists, quotes, code."""
    lines = md_text.splitlines()
    out: list[str] = []
    i = 0
    in_code = False

    while i < len(lines):
        line = lines[i]

        if line.strip().startswith("```"):
            if in_code:
                out.append("</code></pre>")
                in_code = False
            else:
                out.append("<pre><code>")
                in_code = True
            i += 1
            continue

        if in_code:
            out.append(html.escape(line))
            i += 1
            continue

        stripped = line.strip()
        if not stripped:
            i += 1
            continue

        if stripped == "---":
            out.append("<hr />")
            i += 1
            continue

        # Headings
        heading = re.match(r"^(#{1,4})\s+(.*)$", stripped)
        if heading:
            level = len(heading.group(1))
            out.append(f"<h{level}>{inline_md(heading.group(2))}</h{level}>")
            i += 1
            continue

        # Blockquote
        if stripped.startswith(">"):
            quote_lines = []
            while i < len(lines) and lines[i].strip().startswith(">"):
                quote_lines.append(lines[i].strip().lstrip(">").strip())
                i += 1
            out.append(f"<blockquote>{'<br />'.join(inline_md(q) for q in quote_lines if q)}</blockquote>")
            continue

        # Tables
        if stripped.startswith("|") and i + 1 < len(lines) and re.match(r"^\|[\s:\-|]+\|$", lines[i + 1].strip()):
            header_cells = [c.strip() for c in stripped.strip("|").split("|")]
            i += 2
            rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")])
                i += 1
            table_html = ["<div class='md-table-wrap'><table><thead><tr>"]
            for cell in header_cells:
                table_html.append(f"<th>{inline_md(cell)}</th>")
            table_html.append("</tr></thead><tbody>")
            for row in rows:
                table_html.append("<tr>")
                for cell in row:
                    table_html.append(f"<td>{inline_md(cell)}</td>")
                table_html.append("</tr>")
            table_html.append("</tbody></table></div>")
            out.append("".join(table_html))
            continue

        # Unordered list
        if re.match(r"^[-*]\s+", stripped):
            items = []
            while i < len(lines) and re.match(r"^[-*]\s+", lines[i].strip()):
                items.append(re.sub(r"^[-*]\s+", "", lines[i].strip()))
                i += 1
            out.append("<ul>" + "".join(f"<li>{inline_md(item)}</li>" for item in items) + "</ul>")
            continue

        # Ordered list
        if re.match(r"^\d+\.\s+", stripped):
            items = []
            while i < len(lines) and re.match(r"^\d+\.\s+", lines[i].strip()):
                items.append(re.sub(r"^\d+\.\s+", "", lines[i].strip()))
                i += 1
            out.append("<ol>" + "".join(f"<li>{inline_md(item)}</li>" for item in items) + "</ol>")
            continue

        # Paragraph
        para = [stripped]
        i += 1
        while i < len(lines):
            nxt = lines[i].strip()
            if (
                not nxt
                or nxt.startswith(("#", ">", "|", "```", "---"))
                or re.match(r"^[-*]\s+", nxt)
                or re.match(r"^\d+\.\s+", nxt)
            ):
                break
            para.append(nxt)
            i += 1
        out.append(f"<p>{inline_md(' '.join(para))}</p>")

    if in_code:
        out.append("</code></pre>")
    return "\n".join(out)


def build() -> None:
    if DIST.exists():
        shutil.rmtree(DIST)
    DIST.mkdir(parents=True, exist_ok=True)

    campaign = load_json("campaign.json")
    budget = load_json("budget.json")
    markets = load_json("markets.json")
    kpis = load_json("kpis.json")
    calendar = load_json("calendar.json")

    # Copy static assets
    shutil.copytree(ROOT / "assets" / "images", DIST / "assets" / "images")
    shutil.copy2(ROOT / "site" / "styles.css", DIST / "styles.css")
    shutil.copy2(ROOT / "site" / "app.js", DIST / "app.js")

    # Pre-render all 10 strategy documents
    compiled_docs = []
    for doc in campaign["documents"]:
        raw_md = (ROOT / doc["path"]).read_text(encoding="utf-8")
        compiled_docs.append(
            {
                "id": doc["id"],
                "title": doc["title"],
                "path": doc["path"],
                "html": md_to_html(raw_md),
            }
        )

    payload = {
        "campaign": campaign,
        "budget": budget,
        "markets": markets,
        "kpis": kpis,
        "calendar": calendar,
        "docs": compiled_docs,
    }
    payload_json = json.dumps(payload, ensure_ascii=False).replace("</", "<\\/")

    # Build Markdown executive summary bundle for Releases
    exec_md_parts = [
        f"# {campaign['campaign']['maison']} — {campaign['campaign']['product']}: {campaign['campaign']['title']}",
        f"*{campaign['campaign']['season']} · {campaign['campaign']['region']} · {campaign['campaign']['start_date']} to {campaign['campaign']['end_date']}*",
        "",
        f"> {campaign['campaign']['disclaimer']}",
        "",
    ]
    for doc in campaign["documents"]:
        exec_md_parts.append("\n---\n")
        exec_md_parts.append((ROOT / doc["path"]).read_text(encoding="utf-8"))
    (DIST / "full-campaign-dossier.md").write_text("\n".join(exec_md_parts), encoding="utf-8")

    # Render index.html
    index_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{html.escape(campaign['campaign']['maison'])} · {html.escape(campaign['campaign']['product'])} — {html.escape(campaign['campaign']['title'])}</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;1,400&family=Inter:wght@300;400;500;600&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="styles.css" />
</head>
<body>
  <header class="site-nav">
    <div class="nav-inner">
      <a href="#top" class="brand-mark">LOUIS VUITTON <span>· SS27 EUROPE</span></a>
      <nav class="nav-links">
        <a href="#lookbook">Lookbook</a>
        <a href="#markets">Markets</a>
        <a href="#budget">Budget</a>
        <a href="#calendar">Calendar</a>
        <a href="#kpis">KPIs</a>
        <a href="#dossier">Dossier</a>
      </nav>
    </div>
  </header>

  <main id="top">
    <section class="hero">
      <div class="hero-media">
        <img src="assets/images/hero-salon.jpg" alt="Parisian Haussmannian salon hero mood visual" />
        <div class="hero-scrim"></div>
      </div>
      <div class="hero-content">
        <p class="eyebrow">Capucines Mini · Taurillon Leather · {html.escape(campaign['campaign']['season'])} Europe</p>
        <h1><em>{html.escape(campaign['campaign']['title'])}.</em></h1>
        <p class="hero-sub">Named after Rue Neuve-des-Capucines, where the Maison opened its first doors in 1854. A minimalist, atelier-first European campaign uniting ten private client salons and quiet editorial permanence.</p>
        <div class="hero-actions">
          <a href="#dossier" class="btn-primary">Read Strategy Dossier</a>
          <a href="#markets" class="btn-ghost">Explore 6 Markets</a>
        </div>
      </div>
    </section>

    <section class="disclaimer-bar">
      <div class="container">
        <p><strong>Concept Submission Note:</strong> {html.escape(campaign['campaign']['disclaimer'])}</p>
      </div>
    </section>

    <section class="metrics-strip">
      <div class="container metrics-grid" id="headline-metrics"></div>
    </section>

    <section id="lookbook" class="section">
      <div class="container">
        <div class="section-head">
          <p class="eyebrow">Creative Direction</p>
          <h2>Visual Narrative &amp; SS27 Palette</h2>
          <p class="lead">Natural European daylight, calm architectural negative space, and tactile focus on full-grain Taurillon leather. Click any colorway below to inspect its hardware and allocation tier.</p>
        </div>
        <div class="visual-grid" id="visual-grid"></div>
        <div class="colorway-panel">
          <div class="swatch-row" id="swatch-row"></div>
          <div class="swatch-detail" id="swatch-detail"></div>
        </div>
      </div>
    </section>

    <section id="markets" class="section section-alt">
      <div class="container">
        <div class="section-head">
          <p class="eyebrow">European Markets</p>
          <h2>Unified Code, Local Cultural Rhythm</h2>
          <p class="lead">Select a market to inspect transcreated copy, flagship print partners, regional budget share, and Private Client Salon schedules.</p>
        </div>
        <div class="market-tabs" id="market-tabs"></div>
        <div class="market-card" id="market-card"></div>
      </div>
    </section>

    <section id="budget" class="section">
      <div class="container">
        <div class="section-head row-between">
          <div>
            <p class="eyebrow">Investment Model</p>
            <h2>€8,500,000 Allocation Breakdown</h2>
          </div>
          <div class="toggle-group" role="tablist">
            <button type="button" class="toggle-btn active" data-view="pillars">By Pillar</button>
            <button type="button" class="toggle-btn" data-view="markets">By Market</button>
          </div>
        </div>
        <div class="bars-container" id="budget-bars"></div>
      </div>
    </section>

    <section id="calendar" class="section section-alt">
      <div class="container">
        <div class="section-head">
          <p class="eyebrow">24-Week Rollout · 1 Mar – 15 Aug 2027</p>
          <h2>SS27 Campaign Timeline</h2>
          <p class="lead">Click any phase to review objectives and key operational deliverables across Europe.</p>
        </div>
        <div class="timeline-track" id="timeline-track"></div>
        <div class="phase-detail" id="phase-detail"></div>
      </div>
    </section>

    <section id="kpis" class="section">
      <div class="container">
        <div class="section-head">
          <p class="eyebrow">Performance Architecture</p>
          <h2>Revenue Bridge &amp; KPI Scorecard</h2>
        </div>
        <div class="bridge-grid" id="revenue-bridge"></div>
        <div class="kpi-grid" id="kpi-grid"></div>
      </div>
    </section>

    <section id="dossier" class="section section-alt">
      <div class="container">
        <div class="section-head row-between">
          <div>
            <p class="eyebrow">Complete Strategy Library</p>
            <h2>10 Brand Management Deliverables</h2>
          </div>
          <a href="full-campaign-dossier.md" class="btn-outline" download>Download Full Markdown</a>
        </div>
        <div class="dossier-layout">
          <aside class="dossier-nav" id="dossier-nav"></aside>
          <article class="dossier-content" id="dossier-content"></article>
        </div>
      </div>
    </section>
  </main>

  <footer class="site-footer">
    <div class="container footer-inner">
      <div>
        <p class="footer-brand">Capucines Mini · <em>Quietly Unmistakable</em></p>
        <p class="footer-meta">SS27 European Marketing Campaign · Built &amp; validated automatically via GitHub Actions.</p>
      </div>
      <div class="footer-links">
        <a href="https://github.com/vanichavan03-prog/lv-marketing-campaign" target="_blank" rel="noopener">GitHub Repository</a>
      </div>
    </div>
  </footer>

  <script id="campaign-data" type="application/json">{payload_json}</script>
  <script src="app.js"></script>
</body>
</html>
"""
    (DIST / "index.html").write_text(index_html, encoding="utf-8")
    (DIST / ".nojekyll").write_text("", encoding="utf-8")
    print(f"Built static microsite in {DIST} ({len(compiled_docs)} docs, {len(campaign['visuals'])} visuals)")


if __name__ == "__main__":
    build()
