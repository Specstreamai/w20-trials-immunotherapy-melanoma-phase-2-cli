#!/usr/bin/env python3
"""Zero dependency Python CLI to inspect the Industry Phase 2 Melanoma Oncology Clinical Trial Sponsors (2026 Sample) CSV sample."""

from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path

SAMPLE_CSV = Path(__file__).with_name("sample.csv")
FULL_DATASET_URL = "https://specstream.ai/data/clinical-trial-sponsor-lists/industry-phase-2-melanoma-trial-sponsors"


def main() -> int:
    ap = argparse.ArgumentParser(description="Inspect and filter the SpecStream 50 row sample CSV.")
    ap.add_argument("--search", default="", help="Case insensitive substring filter across all columns.")
    ap.add_argument("--limit", type=int, default=10, help="Maximum rows to print.")
    ap.add_argument("--json", action="store_true", help="Output matching rows as JSON.")
    args = ap.parse_args()

    q = args.search.strip().lower()
    with SAMPLE_CSV.open("r", encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))

    if q:
        rows = [r for r in rows if any(q in (v or "").lower() for v in r.values())]

    out = rows[: max(1, args.limit)]
    if args.json:
        print(json.dumps(out, indent=2, ensure_ascii=False))
    else:
        for i, r in enumerate(out, 1):
            vals = " | ".join(f"{k}={v}" for k, v in list(r.items())[:5])
            print(f"{i}. {vals}")
        print(f"\nShowing {len(out)} of {len(rows)} matching sample rows. Full dataset (105 rows): {FULL_DATASET_URL}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
