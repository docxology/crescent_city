"""Citation and bibliography consistency tests."""

from __future__ import annotations

import re
from pathlib import Path

import pytest
import yaml


def _bib_keys(manuscript_dir: Path) -> set[str]:
    bib = (manuscript_dir / "references.bib").read_text(encoding="utf-8")
    return set(re.findall(r"@\w+\{([^,\s]+),", bib))


def _manuscript_citation_keys(manuscript_dir: Path, bib_keys: set[str]) -> set[str]:
    cited: set[str] = set()
    for path in sorted(manuscript_dir.glob("*.md")):
        if path.name.startswith("99_"):
            continue
        cited.update(
            key for key in re.findall(r"@([A-Za-z0-9_]+)", path.read_text(encoding="utf-8")) if key in bib_keys
        )
    return cited


def _reserve_keys(manuscript_dir: Path) -> set[str]:
    config = yaml.safe_load((manuscript_dir / "config.yaml").read_text(encoding="utf-8"))
    return set(config["bibliography"].get("reserve_keys", []))


class TestCitations:
    """Validate citation–bibliography consistency and density."""

    def test_bib_exists(self, manuscript_dir: Path) -> None:
        assert (manuscript_dir / "references.bib").exists()

    def test_bib_has_minimum_entries(self, manuscript_dir: Path) -> None:
        bib = (manuscript_dir / "references.bib").read_text()
        entries = re.findall(r"@\w+\{", bib)
        assert len(entries) >= 50, f"Expected >=50 bib entries, got {len(entries)}"

    def test_citation_keys_match_bib(self, manuscript_dir: Path) -> None:
        bib = (manuscript_dir / "references.bib").read_text()
        bib_keys = set(re.findall(r"@\w+\{(\w+)", bib))

        cited_keys = set()
        for f in sorted(manuscript_dir.glob("*.md")):
            if f.name.startswith("99_"):
                continue
            for m in re.findall(r"\[@(\w+)\]", f.read_text()):
                cited_keys.add(m)

        skip = {"key", "sec", "cite", "citep", "citet", "citeyear", "citation", "citation_key"}
        cited_keys -= skip

        missing = cited_keys - bib_keys
        assert not missing, f"Cited keys missing from bib: {sorted(missing)}"

    def test_citation_density_above_floor(self, manuscript_dir: Path) -> None:
        from src.citation_metrics import citation_density_for_files
        from src.config import load_project_config

        files = {}
        for f in sorted(manuscript_dir.glob("*.md")):
            if f.name.startswith("99_"):
                continue
            files[f.name] = f.read_text(encoding="utf-8")
        _, density = citation_density_for_files(files)
        floor = load_project_config(manuscript_dir / "config.yaml").prose.citation_density_min_per_1000
        assert density >= floor, f"Density {density:.2f} below {floor}/1 000 words"

    def test_citation_density_expands_groups_and_counts_repeats(self) -> None:
        from src.citation_metrics import citation_density, count_words, extract_citation_occurrences

        text = "First [@alpha; @beta], then [@alpha] and [@sec:methodology]."
        assert extract_citation_occurrences(text) == ["alpha", "beta", "alpha"]
        expected = (3 / count_words(text)) * 1000
        assert citation_density(text) == pytest.approx(expected)

    def test_pipeline_and_figure_use_the_same_density(self, tmp_path: Path) -> None:
        from src._figures.manuscript_metrics import plot_citation_density
        from src.citation_metrics import citation_density, citation_density_for_files

        text = "One [@alpha; @beta] and again [@alpha].\n"
        manuscript = tmp_path / "manuscript"
        manuscript.mkdir()
        (manuscript / "01_section.md").write_text("# Section\n\n" + text, encoding="utf-8")
        (manuscript / "config.yaml").write_text(
            "prose:\n  citation_density_min_per_1000: 0.5\n", encoding="utf-8"
        )

        pipeline_density = citation_density_for_files({"01_section.md": "# Section\n\n" + text})[1]
        figure_density = citation_density("# Section\n\n" + text)
        svg = plot_citation_density(manuscript, tmp_path / "out")
        svg_text = Path(svg).with_suffix(".svg").read_text(encoding="utf-8")

        assert pipeline_density == pytest.approx(figure_density)
        assert figure_density == pytest.approx(3 / len(("# Section\n\n" + text).split()) * 1000)
        assert "Floor: 0.5 / 1k" in svg_text

    def test_plot_citation_density_skips_pandoc_comment_sections(self, tmp_path: Path) -> None:
        from src._figures.manuscript_metrics import plot_citation_density

        manuscript = tmp_path / "manuscript"
        manuscript.mkdir()
        (manuscript / "00_comment.md").write_text("[comment]: # (Generated header)\n", encoding="utf-8")
        (manuscript / "01_section.md").write_text("# Section\n\nOne [@alpha].\n", encoding="utf-8")
        (manuscript / "config.yaml").write_text(
            "prose:\n  citation_density_min_per_1000: 0.5\n", encoding="utf-8"
        )

        svg = plot_citation_density(manuscript, tmp_path / "out")
        svg_text = Path(svg).with_suffix(".svg").read_text(encoding="utf-8")

        assert "01. Section" in svg_text
        assert "00_comment" not in svg_text

    def test_unique_citation_count(self, manuscript_dir: Path) -> None:
        from src.citation_metrics import extract_citation_occurrences

        keys = set()
        for f in sorted(manuscript_dir.glob("*.md")):
            if f.name.startswith("99_"):
                continue
            keys.update(extract_citation_occurrences(f.read_text(encoding="utf-8")))
        assert len(keys) >= 40, f"Only {len(keys)} unique citation keys"

    def test_unreserved_bibliography_entries_are_cited(self, manuscript_dir: Path) -> None:
        bib_keys = _bib_keys(manuscript_dir)
        reserve_keys = _reserve_keys(manuscript_dir)
        cited_keys = _manuscript_citation_keys(manuscript_dir, bib_keys)

        unknown_reserve_keys = reserve_keys - bib_keys
        assert not unknown_reserve_keys, f"Reserve keys missing from bib: {sorted(unknown_reserve_keys)}"

        unreserved_unused = bib_keys - cited_keys - reserve_keys
        assert not unreserved_unused, "Uncited non-reserve BibTeX keys: " + ", ".join(sorted(unreserved_unused))

    def test_reserve_bibliography_audit_is_documented(self, project_root: Path, manuscript_dir: Path) -> None:
        reserve_keys = _reserve_keys(manuscript_dir)
        ledger = (project_root / "docs" / "claim_ledger.md").read_text(encoding="utf-8")

        assert "## Reserve Bibliography Audit" in ledger
        assert "Unused non-reserve entries | 0 | none" in ledger
        for key in reserve_keys:
            assert f"`{key}`" in ledger
