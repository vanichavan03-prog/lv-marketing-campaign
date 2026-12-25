# Louis Vuitton — Capucines Mini: *“Quietly Unmistakable”*
### Spring/Summer 2027 · European Markets Marketing Campaign

[![Validate & Build Campaign](https://github.com/vanichavan03-prog/lv-marketing-campaign/actions/workflows/validate-and-build.yml/badge.svg)](https://github.com/vanichavan03-prog/lv-marketing-campaign/actions/workflows/validate-and-build.yml)
[![Deploy Campaign Microsite](https://github.com/vanichavan03-prog/lv-marketing-campaign/actions/workflows/deploy-pages.yml/badge.svg)](https://github.com/vanichavan03-prog/lv-marketing-campaign/actions/workflows/deploy-pages.yml)

> **Concept Disclaimer:** This repository is an independent **marketing strategy & brand management portfolio submission** created for planning and demonstration purposes. All budgets, pricing benchmarks, salon schedules, and KPI targets are illustrative industry assumptions — not official LVMH or Louis Vuitton disclosures. Concept visuals in `assets/images/` are AI-generated creative direction mockups depicting the campaign aesthetic (not official Louis Vuitton photography).

---

## Executive Snapshot

| Parameter | Detail |
|---|---|
| **Product Focus** | **Capucines Mini** (Taurillon Full-Grain Calfskin Leather) |
| **Campaign Concept** | ***Quietly Unmistakable*** — Atelier-first, minimalist luxury positioning |
| **Region** | **Europe** (6 Tiered Markets: France, Italy, UK, Switzerland, Germany, Spain) |
| **Launch Window** | **SS27** · 24 Weeks (1 March – 15 August 2027) |
| **Illustrative Budget** | **€8,500,000** (100% allocated across 6 pillars & 6 markets) |
| **Revenue Target** | **€29,750,000** attributed revenue (**3.5×** campaign return benchmark) |
| **Core Experiential Anchor** | **10 Private Client Salons** · 2,400 targeted VIC & HNW appointments |
| **Live Microsite** | [GitHub Pages Campaign Deck](https://vanichavan03-prog.github.io/lv-marketing-campaign/) *(published automatically from `main`)* |

---

## Creative Preview

| Hero Salon Atmosphere | Atelier Savoir-Faire |
|---|---|
| ![Hero Salon Concept](assets/images/hero-salon.jpg) | ![Atelier Craftsmanship Concept](assets/images/atelier-craft.jpg) |
| *Parisian Haussmannian salon mood for SS27 reveal* | *Macro saddle-stitching & Taurillon leather narrative* |

| Milan Architectural Editorial | Private Client Salon Architecture |
|---|---|
| ![Milan Courtyard Concept](assets/images/milan-courtyard.jpg) | ![Private Salon Concept](assets/images/private-salon.jpg) |
| *European daylight lifestyle direction* | *Intimate travertine & linen salon scenography* |

---

## Repository Structure

```text
lv-marketing-campaign/
├── README.md                                # Executive summary & navigation hub
├── docs/                                    # 10 structured Product & Brand Management deliverables
│   ├── 01-executive-summary.md
│   ├── 02-product-brand-architecture.md
│   ├── 03-european-market-strategy.md
│   ├── 04-audience-personas.md
│   ├── 05-creative-brief-direction.md
│   ├── 06-messaging-and-copy-deck.md
│   ├── 07-media-plan-and-activations.md
│   ├── 08-content-calendar-ss27.md
│   ├── 09-budget-and-kpi-framework.md
│   └── 10-risk-compliance-governance.md
├── data/                                    # Single-source-of-truth structured data (CI-validated)
│   ├── campaign.json
│   ├── markets.json
│   ├── budget.json
│   ├── kpis.json
│   └── calendar.json
├── assets/images/                           # AI-generated creative direction mockups
├── site/                                    # Quiet-luxury interactive presentation assets (CSS/JS)
├── scripts/
│   ├── validate_campaign.py                 # Automated integrity checks (sums, schemas, assets, docs)
│   └── build_site.py                        # Compiles JSON + Markdown + visuals into dist/ microsite
└── .github/
    ├── workflows/
    │   ├── validate-and-build.yml           # PR & push CI validation + artifact build
    │   ├── deploy-pages.yml                 # Automated GitHub Pages publishing
    │   └── release-package.yml              # Automated ZIP + brief release packaging on tag
    ├── ISSUE_TEMPLATE/                      # Structured templates for deliverables & market rollouts
    └── pull_request_template.md             # Brand equity & compliance PR review checklist
```

---

## GitHub Automation Architecture

1. **Automated Data Validation (`validate-and-build.yml`)**  
   Every pull request and push to `main` executes `scripts/validate_campaign.py`, verifying JSON schemas, exact budget reconciliation (`€8,500,000` / `100.0%` across both pillars and markets), KPI mathematical consistency, calendar phase continuity, document completeness, and image references.
2. **Automated Microsite Build & Publishing (`deploy-pages.yml`)**  
   `scripts/build_site.py` compiles the structured data files, full Markdown strategy library, and creative direction visuals into a responsive, quiet-luxury **interactive campaign presentation** and deploys it automatically to GitHub Pages.
3. **Automated Release Packaging (`release-package.yml`)**  
   Tagging a release (e.g., `v1.0.0-ss27`) automatically validates the workspace, builds the static presentation, bundles the complete strategy submission + data + visuals into a downloadable `.zip`, and attaches it to the GitHub Release.
4. **Governance & Review Workflow**  
   Campaign workstreams are managed via GitHub Milestones and Issues, authored on feature branches, reviewed against brand equity checklists inside Pull Requests, and merged into `main`.

---

## Key Strategic Documents

- [01 · Executive Summary](docs/01-executive-summary.md)
- [02 · Product & Brand Architecture](docs/02-product-brand-architecture.md)
- [03 · European Market Strategy](docs/03-european-market-strategy.md)
- [04 · Audience Personas](docs/04-audience-personas.md)
- [05 · Creative Brief & Art Direction](docs/05-creative-brief-direction.md)
- [06 · Messaging & Localized Copy Deck](docs/06-messaging-and-copy-deck.md)
- [07 · Media Plan & Experiential Activations](docs/07-media-plan-and-activations.md)
- [08 · SS27 Content & Launch Calendar](docs/08-content-calendar-ss27.md)
- [09 · Budget Allocation & KPI Framework](docs/09-budget-and-kpi-framework.md)
- [10 · Risk, ESG & Governance](docs/10-risk-compliance-governance.md)
