#!/usr/bin/env python3
"""Automated CI validator for the LV Capucines Mini SS27 campaign repository.

Checks:
1. Required JSON data files exist and parse cleanly.
2. Exact budget reconciliation (€8,500,000 and 100.0% across both pillars and markets).
3. Market budget cross-check between budget.json and markets.json.
4. Salon counts and total appointment slot reconciliation.
5. KPI revenue bridge and conversion arithmetic consistency.
6. Calendar phase continuity (Weeks 1..24 with zero gaps or overlaps).
7. Every referenced strategy document and visual asset exists on disk.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"


def load_json(name: str) -> dict:
    path = DATA_DIR / name
    if not path.is_file():
        raise AssertionError(f"Missing required data file: {path.relative_to(ROOT)}")
    with path.open("r", encoding="utf-8") as fh:
        return json.load(fh)


def main() -> int:
    errors: list[str] = []

    def check(condition: bool, message: str) -> None:
        if not condition:
            errors.append(message)

    try:
        campaign = load_json("campaign.json")
        budget = load_json("budget.json")
        markets = load_json("markets.json")
        kpis = load_json("kpis.json")
        calendar = load_json("calendar.json")
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    # 1. Budget reconciliation
    total_budget = budget["total_budget_eur"]
    pillar_sum = sum(p["amount_eur"] for p in budget["pillars"])
    pillar_pct = round(sum(p["share_pct"] for p in budget["pillars"]), 4)
    check(pillar_sum == total_budget, f"Pillar budget sum {pillar_sum} != {total_budget}")
    check(pillar_pct == 100.0, f"Pillar share sum {pillar_pct}% != 100.0%")

    market_budget_sum = sum(m["amount_eur"] for m in budget["market_allocations"])
    market_pct = round(sum(m["share_pct"] for m in budget["market_allocations"]), 4)
    check(market_budget_sum == total_budget, f"Market budget sum {market_budget_sum} != {total_budget}")
    check(market_pct == 100.0, f"Market share sum {market_pct}% != 100.0%")

    # 2. Cross-check markets.json vs budget.json
    budget_by_code = {m["code"]: m["amount_eur"] for m in budget["market_allocations"]}
    markets_list = markets["markets"]
    check(len(markets_list) == len(budget_by_code), "Market count mismatch between markets.json and budget.json")
    for market in markets_list:
        code = market["code"]
        expected = budget_by_code.get(code)
        check(
            expected == market["budget_eur"],
            f"Budget mismatch for {code}: markets.json={market['budget_eur']} vs budget.json={expected}",
        )

    # 3. Salon count & slot reconciliation
    all_salons = [salon for m in markets_list for salon in m["salons"]]
    total_slots = sum(s["slots"] for s in all_salons)
    check(len(all_salons) == markets["total_salons"], f"Salon count {len(all_salons)} != {markets['total_salons']}")
    check(total_slots == markets["total_target_slots"], f"Salon slots {total_slots} != {markets['total_target_slots']}")
    check(
        markets["local_vic_target_share_pct"] + markets["cultural_traveler_target_share_pct"] == 100,
        "Local VIC + cultural traveler target share must equal 100%",
    )

    # 4. KPI arithmetic checks
    check(
        kpis["salon_appointments_target"] == total_slots,
        f"KPI salon appointments {kpis['salon_appointments_target']} != {total_slots}",
    )
    expected_units = round(kpis["salon_appointments_target"] * (kpis["salon_conversion_rate_pct"] / 100.0))
    check(
        kpis["salon_direct_units_target"] == expected_units,
        f"KPI direct salon units {kpis['salon_direct_units_target']} != {expected_units}",
    )
    bridge_sum = sum(item["amount_eur"] for item in kpis["revenue_bridge"])
    check(bridge_sum == kpis["revenue_target_eur"], f"Revenue bridge sum {bridge_sum} != {kpis['revenue_target_eur']}")
    actual_ratio = round(kpis["revenue_target_eur"] / total_budget, 2)
    check(actual_ratio == kpis["return_ratio_target"], f"Return ratio {actual_ratio} != {kpis['return_ratio_target']}")

    # 5. Calendar continuity (Weeks 1..24)
    covered_weeks: list[int] = []
    for phase in calendar["phases"]:
        check(phase["week_start"] <= phase["week_end"], f"Invalid week range in phase {phase['name']}")
        covered_weeks.extend(range(phase["week_start"], phase["week_end"] + 1))
    expected_weeks = list(range(1, calendar["total_weeks"] + 1))
    check(covered_weeks == expected_weeks, f"Calendar weeks {covered_weeks} != continuous {expected_weeks}")

    # 6. Referenced documents & visual assets exist
    for doc in campaign["documents"]:
        doc_path = ROOT / doc["path"]
        check(doc_path.is_file() and doc_path.stat().st_size > 200, f"Missing or empty doc: {doc['path']}")

    for visual in campaign["visuals"]:
        vis_path = ROOT / visual["file"]
        check(vis_path.is_file() and vis_path.stat().st_size > 1000, f"Missing or invalid visual: {visual['file']}")

    # 7. Core repo scaffolding present
    for required in ["README.md", "site/styles.css", "site/app.js", "scripts/build_site.py"]:
        check((ROOT / required).is_file(), f"Missing required file: {required}")

    if errors:
        print("CAMPAIGN VALIDATION FAILED:", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    print("Campaign validation passed!")
    print(f"  - Budget verified: EUR {total_budget:,.0f} across {len(budget['pillars'])} pillars & {len(markets_list)} markets")
    print(f"  - Salons verified: {len(all_salons)} European houses, {total_slots:,} target appointments")
    print(f"  - Revenue verified: EUR {kpis['revenue_target_eur']:,.0f} ({actual_ratio:.2f}x ratio)")
    print(f"  - Calendar verified: {len(calendar['phases'])} phases, Weeks 1-{calendar['total_weeks']} continuous")
    print(f"  - Assets verified: {len(campaign['documents'])} docs & {len(campaign['visuals'])} visuals")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
