"""AI Agent Frameworks Directory — CLI.

Search, filter, and export a curated registry of open-source agent frameworks,
and regenerate the README from it.
"""

from __future__ import annotations

import argparse
import json
import sys
from dataclasses import asdict
from pathlib import Path

from __version__ import __version__
from data import FRAMEWORKS, Category, Framework


def _matches(f: Framework, query: str) -> bool:
    q = query.lower()
    hay = " ".join([f.name, f.org, f.category.value, f.language,
                    f.license, f.note, " ".join(f.tags)]).lower()
    return q in hay


def _to_dict(f: Framework) -> dict:
    out = asdict(f)
    out["category"] = f.category.value
    out["tags"] = list(f.tags)
    return out


def _print_table(fws: list[Framework]) -> None:
    if not fws:
        print("No frameworks matched.")
        return
    width = max(len(f.name) for f in fws)
    for f in sorted(fws, key=lambda f: (f.category.value, f.name.lower())):
        print(f"  {f.name.ljust(width)}  {f.org:<22} {f.language:<14} [{f.category.label}]")


def cmd_list(args: argparse.Namespace) -> int:
    fws = list(FRAMEWORKS)
    if args.category:
        fws = [f for f in fws if f.category.value == args.category]
    if args.language:
        fws = [f for f in fws if args.language.lower() in f.language.lower()]
    _print_table(fws)
    print(f"\n{len(fws)} framework(s).")
    return 0


def cmd_search(args: argparse.Namespace) -> int:
    fws = [f for f in FRAMEWORKS if _matches(f, args.query)]
    _print_table(fws)
    print(f"\n{len(fws)} match(es) for {args.query!r}.")
    return 0


def cmd_categories(_: argparse.Namespace) -> int:
    counts: dict[str, int] = {}
    for f in FRAMEWORKS:
        counts[f.category.label] = counts.get(f.category.label, 0) + 1
    width = max(len(k) for k in counts)
    for label in sorted(counts):
        print(f"{label.ljust(width)}  {counts[label]}")
    print(f"\n{len(counts)} categories, {len(FRAMEWORKS)} frameworks.")
    return 0


def cmd_stats(_: argparse.Namespace) -> int:
    print(f"frameworks: {len(FRAMEWORKS)}")
    print(f"languages:  {len({f.language for f in FRAMEWORKS})}")
    print(f"categories: {len({f.category for f in FRAMEWORKS})}")
    return 0


def cmd_export(args: argparse.Namespace) -> int:
    rows = [_to_dict(f) for f in FRAMEWORKS]
    if args.format == "json":
        print(json.dumps(rows, indent=2))
    else:
        import csv
        cols = ["name", "org", "category", "language", "license", "repo"]
        w = csv.writer(sys.stdout)
        w.writerow(cols)
        for r in rows:
            w.writerow([r.get(c, "") for c in cols])
    return 0


def cmd_generate(_: argparse.Namespace) -> int:
    from report import generate
    readme = Path(__file__).parent / "README.md"
    readme.write_text(generate() + "\n", encoding="utf-8")
    print(f"Wrote {readme} ({len(FRAMEWORKS)} frameworks).")
    return 0


def cmd_version(_: argparse.Namespace) -> int:
    print(f"agent-frameworks-directory {__version__}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="agent-dir", description="AI Agent Frameworks Directory CLI")
    p.add_argument("-V", "--version", action="version", version=f"%(prog)s {__version__}")
    sub = p.add_subparsers(dest="command")

    pl = sub.add_parser("list", help="List frameworks")
    pl.add_argument("--category", choices=[c.value for c in Category])
    pl.add_argument("--language", help="Filter by language substring (e.g. Python, TypeScript)")
    pl.set_defaults(func=cmd_list)

    ps = sub.add_parser("search", help="Search name/org/note/tags")
    ps.add_argument("query")
    ps.set_defaults(func=cmd_search)

    sub.add_parser("categories", help="List categories + counts").set_defaults(func=cmd_categories)
    sub.add_parser("stats", help="Registry statistics").set_defaults(func=cmd_stats)

    pe = sub.add_parser("export", help="Export the registry")
    pe.add_argument("--format", choices=["json", "csv"], default="json")
    pe.set_defaults(func=cmd_export)

    sub.add_parser("generate", help="Regenerate README.md").set_defaults(func=cmd_generate)
    sub.add_parser("version", help="Print version").set_defaults(func=cmd_version)
    return p


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()
    if not getattr(args, "command", None):
        parser.print_help()
        sys.exit(0)
    sys.exit(args.func(args))


if __name__ == "__main__":
    main()
