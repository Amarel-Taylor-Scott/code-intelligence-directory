# Contributing

This is a curated directory of public **deterministic code-intelligence tools**.
Listings are pointers to upstream repos/specs (name, org, category, license) — no
third-party code is vendored.

## Add or update an entry

1. Edit [`data.py`](data.py) — add a `Tool(...)` with the correct category, the
   `open_source` flag, the EXACT license (or `"Proprietary"` / `"Open spec"` for a
   protocol), a short note, and the canonical link. Omit anything you can't verify.
2. Run `python main.py generate` to refresh `README.md`.
3. Run `pytest -q`.
4. Open a PR linking the project / spec.

## Quality bar

- Keep the focus on **deterministic** (AST/parser-based) code intelligence —
  parsers, structural search, indexers, protocols, code-search platforms. This is
  *not* a list of AI coding assistants.
- Record the EXACT license; mark protocols/specs `"Open spec"` and hosted-only
  products `"Proprietary"`.
- `python main.py generate` must leave `README.md` unchanged in CI.
