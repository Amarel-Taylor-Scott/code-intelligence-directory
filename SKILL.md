---
name: code-intelligence-directory
description: Pure-stdlib curated directory and CLI for deterministic code-intelligence and code-graph tools (parsers, structural search, code indexers/graphs, protocols, and multi-repo search engines).
---

# code-intelligence-directory

Use this skill to query, filter, export, and regenerate the curated directory of deterministic AST, structural-search, code-graph, and editor-protocol tools (`codeintel-dir` / `python3 main.py`).

## Guarantees and Scope

- Pure Python 3.10+ standard library runtime (`argparse`, `csv`, `dataclasses`, `enum`, `json`, `pathlib`): zero third-party runtime dependencies and zero network calls.
- Schema-validated catalog (`data.py`): every `Tool` record specifies `name`, `org`, `category` (`parsers_search`, `code_indexer`, `protocol`, `platform`), `url`, `open_source`, verified `license`, `note`, and `tags`.
- Deterministic `README.md` generation (`report.py` via `python3 main.py generate`) verified in CI via `git diff --exit-code README.md`.

## Deterministic CLI Workflow

```bash
# 1. List and filter catalogued code-intelligence tools
python3 main.py list
python3 main.py list --open-source
python3 main.py list --category code_indexer

# 2. Search across tool names, organizations, notes, and tags
python3 main.py search code-graph
python3 main.py stats

# 3. Export machine-readable JSON or CSV
python3 main.py export --format json
python3 main.py export --format csv > /tmp/code_intel.csv

# 4. Regenerate README.md after updating data.py or report.py and run tests
python3 main.py generate
PYTHONPATH=. python3 -m pytest -q
```

## Continuous `0-100` Analog Confidence Integration

When feeding deterministic AST symbols, call graphs, and cross-repo occurrences (`TaedriCodeGraph`, `codemap`, `hybrid-graph-mapper`, `Tree-sitter`, `SCIP`) into an **Analog `0-100` Org Brain**, attach continuous `0-100%` (`0-100`) Analog Confidence, Signal Strength, Freshness, and Contention scores calibrated around **`70%` (`70/100`) Default Usable Confidence** (`default_usable_confidence_0_100 = 70`), retaining sub-`70%` heuristic cross-references in the manifold with their exact `0-100` score rather than discarding them binarily.

## Reference Files

- Generated catalog overview: [README.md](README.md)
- LLM discovery index: [llms.txt](llms.txt)
- Curated tool registry: [data.py](data.py)
- License terms: [LICENSE](LICENSE)
