"""Code Intelligence & Code-Graph Tools Directory — curated registry.

A catalog of **deterministic code-intelligence tools** — parser/syntax engines,
structural search & rewrite, code indexers & graphs, the protocols that power
editor code navigation, and code-search platforms.

These are AST/parser-based ("deterministic") tools that map, index, and navigate
source code — distinct from AI coding *assistants* and from repo→prompt context
tools. Each entry records: name, org, category, whether it is open source, its
license (or "Proprietary"), a short note, and a canonical link (GitHub repo for
OSS, spec/homepage otherwise). Open protocols are listed with status "Open spec".
Uncertain licenses/URLs are omitted.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum


class Category(Enum):
    parsers_search = "parsers_search"
    code_indexer = "code_indexer"
    protocol = "protocol"
    platform = "platform"

    @property
    def label(self) -> str:
        return {
            "parsers_search": "Parsers & Structural Search",
            "code_indexer": "Code Indexers & Graphs",
            "protocol": "Protocols & Specs",
            "platform": "Code-Search Platforms",
        }[self.value]


@dataclass(frozen=True)
class Tool:
    name: str
    org: str
    category: Category
    url: str               # GitHub repo for OSS, spec/homepage otherwise
    open_source: bool
    license: str           # SPDX-ish id, "Open spec", or "Proprietary"
    note: str = ""
    tags: tuple[str, ...] = field(default_factory=tuple)


# ---------------------------------------------------------------------------
# Registry — curated, public deterministic code-intelligence tools (links only).
# Licenses verified to best effort; uncertain ones omitted.
# ---------------------------------------------------------------------------
TOOLS: list[Tool] = [
    # --- Parsers & structural search ---
    Tool("Tree-sitter", "Tree-sitter", Category.parsers_search,
         "https://github.com/tree-sitter/tree-sitter", True, "MIT",
         note="Incremental parser generator producing concrete syntax trees.",
         tags=("parser", "ast", "popular")),
    Tool("ast-grep", "ast-grep", Category.parsers_search,
         "https://github.com/ast-grep/ast-grep", True, "MIT",
         note="Fast AST-based code search, lint, and rewrite (CLI + library).",
         tags=("ast", "search", "rewrite")),
    Tool("Comby", "comby-tools", Category.parsers_search,
         "https://github.com/comby-tools/comby", True, "Apache-2.0",
         note="Structural code search & replace across many languages.",
         tags=("search", "rewrite")),
    Tool("GritQL", "Grit", Category.parsers_search,
         "https://github.com/getgrit/gritql", True, "MIT",
         note="Query language to search and transform source code structurally.",
         tags=("query", "rewrite")),
    Tool("Semgrep", "Semgrep", Category.parsers_search,
         "https://github.com/semgrep/semgrep", True, "LGPL-2.1",
         note="Lightweight static analysis via pattern matching on code.",
         tags=("static-analysis", "patterns")),

    # --- Code indexers & graphs ---
    Tool("Universal Ctags", "Universal Ctags", Category.code_indexer,
         "https://github.com/universal-ctags/ctags", True, "GPL-2.0",
         note="Generates tag indexes of definitions across many languages.",
         tags=("tags", "index", "classic")),
    Tool("SCIP", "Sourcegraph", Category.code_indexer,
         "https://github.com/sourcegraph/scip", True, "Apache-2.0",
         note="Code-intelligence protocol & indexers (successor to LSIF).",
         tags=("index", "protocol")),
    Tool("Kythe", "Google", Category.code_indexer,
         "https://github.com/kythe/kythe", True, "Apache-2.0",
         note="Language-agnostic code indexing & cross-reference.",
         tags=("index", "cross-ref")),
    Tool("Stack Graphs", "GitHub", Category.code_indexer,
         "https://github.com/github/stack-graphs", True, "MIT",
         note="Name-resolution graphs for precise code navigation.",
         tags=("name-resolution", "graph")),

    # --- Protocols & specs ---
    Tool("Language Server Protocol (LSP)", "Microsoft", Category.protocol,
         "https://microsoft.github.io/language-server-protocol/", True, "Open spec",
         note="Protocol standardizing editor↔language-server features.",
         tags=("lsp", "editors")),
    Tool("LSIF", "Microsoft", Category.protocol,
         "https://lsif.dev", True, "Open spec",
         note="Language Server Index Format for precomputed code intelligence.",
         tags=("index", "precomputed")),

    # --- Code-search platforms ---
    Tool("Sourcegraph", "Sourcegraph", Category.platform,
         "https://sourcegraph.com", False, "Proprietary",
         note="Code search & intelligence platform across many repositories.",
         tags=("search", "platform")),
    Tool("Zoekt", "Sourcegraph", Category.platform,
         "https://github.com/sourcegraph/zoekt", True, "Apache-2.0",
         note="Fast trigram-based code search engine.",
         tags=("search", "trigram")),
]
