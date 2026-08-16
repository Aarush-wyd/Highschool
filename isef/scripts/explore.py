#!/usr/bin/env python3
"""Search and summarize Regeneron ISEF project metadata in this repo."""

from __future__ import annotations

import argparse
import csv
import json
from collections import Counter
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parents[1] / "data"
PROJECTS_CSV = DATA_DIR / "projects.csv"
SUMMARY_JSON = DATA_DIR / "summary.json"


def load_projects(winners_only: bool = False) -> list[dict]:
    rows: list[dict] = []
    with PROJECTS_CSV.open(newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            row["year"] = int(row["year"])
            row["award_count"] = int(row["award_count"] or 0)
            row["is_winner"] = row.get("is_winner", "").lower() == "true"
            if winners_only and not row["is_winner"]:
                continue
            rows.append(row)
    return rows


def matches(row: dict, args: argparse.Namespace) -> bool:
    if args.year and row["year"] != args.year:
        return False
    if args.category and args.category.lower() not in row["category"].lower():
        return False
    if args.country and args.country.lower() not in row["country"].lower():
        return False
    if args.state and args.state.lower() != row["state"].lower():
        return False
    if args.winners_only and not row["is_winner"]:
        return False
    if args.query:
        haystack = " ".join(
            [
                row["title"],
                row["finalists"],
                row["category"],
                row["awards"],
                row["country"],
                row["state"],
            ]
        ).lower()
        if args.query.lower() not in haystack:
            return False
    return True


def cmd_summary(_: argparse.Namespace) -> None:
    summary = json.loads(SUMMARY_JSON.read_text(encoding="utf-8"))
    totals = summary["totals"]
    print(
        f"ISEF projects: {totals['projects']:,} "
        f"({totals['winners']:,} with awards) across "
        f"{totals['years'][0]}–{totals['years'][-1]}"
    )
    print("\nProjects by year:")
    for year, count in summary["projects_by_year"].items():
        winners = summary["winners_by_year"].get(year, 0)
        print(f"  {year}: {count:>5} projects | {winners:>4} winners")
    print("\nTop categories:")
    for category, count in list(summary["projects_by_category"].items())[:12]:
        print(f"  {count:>5}  {category}")


def cmd_search(args: argparse.Namespace) -> None:
    rows = [r for r in load_projects() if matches(r, args)]
    rows.sort(key=lambda r: (r["year"], r["title"]), reverse=True)
    limit = args.limit
    print(f"{len(rows):,} matches (showing {min(limit, len(rows))})")
    for row in rows[:limit]:
        award_note = f" | awards: {row['awards']}" if row["is_winner"] else ""
        loc = row["country"]
        if row["state"]:
            loc = f"{row['state']}, {loc}"
        print(
            f"- [{row['year']}] {row['title']}\n"
            f"  {row['finalists']} · {row['category']} · {loc}{award_note}"
        )


def cmd_stats(args: argparse.Namespace) -> None:
    rows = [r for r in load_projects() if matches(r, args)]
    print(f"{len(rows):,} projects in filter")
    by_year = Counter(r["year"] for r in rows)
    by_cat = Counter(r["category"] for r in rows)
    print("\nBy year:")
    for year in sorted(by_year):
        print(f"  {year}: {by_year[year]}")
    print("\nBy category:")
    for category, count in by_cat.most_common(20):
        print(f"  {count:>5}  {category}")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)

    p_summary = sub.add_parser("summary", help="Print dataset overview")
    p_summary.set_defaults(func=cmd_summary)

    p_search = sub.add_parser("search", help="Search project titles/finalists/awards")
    p_search.add_argument("query", nargs="?", default="", help="Case-insensitive text query")
    p_search.add_argument("--year", type=int)
    p_search.add_argument("--category")
    p_search.add_argument("--country")
    p_search.add_argument("--state")
    p_search.add_argument("--winners-only", action="store_true")
    p_search.add_argument("--limit", type=int, default=25)
    p_search.set_defaults(func=cmd_search)

    p_stats = sub.add_parser("stats", help="Aggregate counts for a filter")
    p_stats.add_argument("query", nargs="?", default="")
    p_stats.add_argument("--year", type=int)
    p_stats.add_argument("--category")
    p_stats.add_argument("--country")
    p_stats.add_argument("--state")
    p_stats.add_argument("--winners-only", action="store_true")
    p_stats.set_defaults(func=cmd_stats)

    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
