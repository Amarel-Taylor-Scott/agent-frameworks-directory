# Contributing

This is a curated directory of public **AI agent frameworks**. Listings are
pointers to upstream projects (name, org, attributes, links) — no third-party
code is vendored. (This is the *frameworks* catalog; tools/APIs agents call live
in a separate directory.)

## Add or update an entry

1. Edit [`data.py`](data.py) — add a `Framework(...)` with accurate org, category,
   language, the exact license, a note, and a repo. Cite a source; omit anything
   you can't verify.
2. Run `python main.py generate` to refresh `README.md`.
3. Run `pytest -q`.
4. Open a PR linking the project.

## Quality bar

- Record the exact license; every entry must link a repository.
- `python main.py generate` must leave `README.md` unchanged in CI.
