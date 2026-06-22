"""Registry integrity + CLI smoke tests (pure stdlib, no network)."""

from __future__ import annotations

import json

import data
import report
import main as cli


def test_registry_nonempty():
    assert len(data.FRAMEWORKS) >= 20


def test_unique_names():
    names = [f.name for f in data.FRAMEWORKS]
    assert len(names) == len(set(names)), "duplicate names"


def test_every_entry_has_repo_and_fields():
    for f in data.FRAMEWORKS:
        assert f.repo, f"{f.name} has no repo"
        assert isinstance(f.category, data.Category)
        assert f.org.strip() and f.language.strip() and f.license.strip()
        assert f.note.strip()


def test_report_generates_markdown():
    md = report.generate()
    assert md.startswith("<!-- AUTO-GENERATED")
    assert "# 🕸️ AI Agent Frameworks Directory" in md
    for label in {f.category.label for f in data.FRAMEWORKS}:
        assert f"### {label}" in md


def test_export_json_roundtrips():
    rows = [cli._to_dict(f) for f in data.FRAMEWORKS]
    back = json.loads(json.dumps(rows))
    assert len(back) == len(data.FRAMEWORKS)
    assert all("name" in r and "category" in r for r in back)


def test_cli_parser_builds():
    parser = cli.build_parser()
    ns = parser.parse_args(["list", "--language", "Python"])
    assert ns.func is cli.cmd_list and ns.language == "Python"
    ns = parser.parse_args(["search", "langgraph"])
    assert ns.func is cli.cmd_search
