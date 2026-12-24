"""Shared Pandoc citation accounting for the Crescent City project.

Citation density is defined as **raw citation occurrences per 1,000 words**:
every key inside a multi-key group such as ``[@a; @b]`` counts once, and a
repeated citation counts each time it appears. Cross-references such as
``[@sec:methodology]`` or ``[@fig:citation_density]`` are not bibliography
citations and are excluded.

The pipeline gate, the citation-density figure, and the test suite all use
this module so they cannot drift into different proxies for the same prose.
"""

from __future__ import annotations

import re
from collections.abc import Iterable, Mapping

try:  # Reuse the Template's canonical cross-reference registry when present.
    from infrastructure.rendering._pandoc_filters import CROSS_REFERENCE_KEY_PREFIXES
except ImportError:  # pragma: no cover - standalone figure/test import
    CROSS_REFERENCE_KEY_PREFIXES = (
        "sec:",
        "fig:",
        "tbl:",
        "eq:",
        "lst:",
        "lem:",
        "cor:",
        "rem:",
        "ax:",
        "claim:",
        "ex:",
        "inv:",
        "conj:",
        "alg:",
    )

_BRACKET_CITE_RE = re.compile(r"\[@[^\]]+\]")
_BARE_CITE_RE = re.compile(r"(?<!\w)@[A-Za-z][A-Za-z0-9_:.-]*")


def _is_cross_reference(key: str) -> bool:
    return key.startswith(CROSS_REFERENCE_KEY_PREFIXES)


def extract_citation_occurrences(text: str) -> list[str]:
    """Return every Pandoc citation key occurrence in *text*, in order.

    Bracketed groups are expanded so ``[@a; @b]`` yields two occurrences,
    while bare citations outside brackets are counted as well. Repeated
    citations are preserved.
    """
    occurrences: list[str] = []
    remainder: list[str] = []
    last = 0
    for match in _BRACKET_CITE_RE.finditer(text):
        remainder.append(text[last : match.start()])
        last = match.end()
        for raw in _BARE_CITE_RE.findall(match.group(0)):
            key = raw[1:]
            if not _is_cross_reference(key):
                occurrences.append(key)
    remainder.append(text[last:])
    for raw in _BARE_CITE_RE.findall("".join(remainder)):
        key = raw[1:]
        if not _is_cross_reference(key):
            occurrences.append(key)
    return occurrences


def count_words(text: str) -> int:
    """Return the whitespace-delimited word count used for density."""
    return len(text.split())


def citation_density(text: str) -> float:
    """Return raw citation occurrences per 1,000 words for *text*."""
    words = max(count_words(text), 1)
    return (len(extract_citation_occurrences(text)) / words) * 1000.0


def citation_density_for_files(files: Mapping[str, str]) -> tuple[int, float]:
    """Return ``(occurrences, density)`` for a ``{filename: text}`` mapping."""
    text = "\n".join(files[name] for name in sorted(files))
    return len(extract_citation_occurrences(text)), citation_density(text)


def citation_occurrences_in_files(files: Mapping[str, str]) -> Iterable[str]:
    """Yield citation occurrences across a ``{filename: text}`` mapping."""
    for name in sorted(files):
        yield from extract_citation_occurrences(files[name])
