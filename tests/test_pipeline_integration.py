"""End-to-end pipeline integration tests.

All tests here depend on the ``pipeline_artifacts`` session fixture,
which runs the pipeline once and shares the artifacts across the
integration suite.
"""

from __future__ import annotations

import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

_PROJECT_DIR = Path(__file__).resolve().parent.parent
_REPO_ROOT = _PROJECT_DIR.parent.parent


def _python_for_project_scripts() -> Path:
    venv_py = _PROJECT_DIR / ".venv" / "bin" / "python"
    return venv_py if venv_py.exists() else Path(sys.executable)


class TestPipeline:
    """Top-level pipeline integration tests."""

    def test_pipeline_runs_cleanly(self) -> None:
        result = subprocess.run(
            [
                str(_python_for_project_scripts()),
                str(_PROJECT_DIR / "scripts" / "run_history_pipeline.py"),
            ],
            capture_output=True,
            text=True,
            cwd=str(_REPO_ROOT),
            timeout=600,
        )
        assert result.returncode == 0, f"Pipeline failed (rc={result.returncode}):\n{result.stdout[-500:]}"

    def test_pipeline_report_json(self, pipeline_artifacts, output_dir: Path) -> None:
        p = output_dir / "pipeline_report.json"
        assert p.exists()
        data = json.loads(p.read_text())
        assert data["checks_passed"] >= 5
        assert data["figures_generated"] >= 25

    def test_manuscript_report_json_snapshot(self, pipeline_artifacts, output_dir: Path) -> None:
        p = output_dir / "manuscript_report.json"
        assert p.exists()
        data = json.loads(p.read_text())
        assert data["total_words"] > 5000
        assert "files" in data and len(data["files"]) >= 30

    def test_review_report_md(self, pipeline_artifacts, output_dir: Path) -> None:
        p = output_dir / "review_report.md"
        assert p.exists()
        text = p.read_text()
        assert len(text) > 200
        assert "Checks" in text


class TestPublishingArtifacts:
    """Publishing artifacts emitted by the pipeline."""

    def test_citation_cff_present(self, pipeline_artifacts, output_dir: Path) -> None:
        p = output_dir / "CITATION.cff"
        assert p.exists()
        body = p.read_text()
        assert "cff-version: " in body
        assert "title: " in body

    def test_zenodo_metadata_present(self, pipeline_artifacts, output_dir: Path) -> None:
        p = output_dir / "zenodo_metadata.json"
        assert p.exists()
        payload = json.loads(p.read_text())
        assert payload["metadata"]["title"]
        assert payload["metadata"]["upload_type"] == "publication"

    def test_self_citation_bibtex_present(self, pipeline_artifacts, output_dir: Path) -> None:
        p = output_dir / "self_citation.bib"
        assert p.exists()
        bib = p.read_text()
        assert bib.startswith("@")

    def test_publishing_artifacts_use_config_metadata(
        self, pipeline_artifacts, output_dir: Path, manuscript_dir: Path
    ) -> None:
        """CITATION.cff must reflect ``docs/manuscript/config.yaml`` (no drift)."""
        import yaml

        cfg = yaml.safe_load((manuscript_dir / "config.yaml").read_text())
        cff_body = (output_dir / "CITATION.cff").read_text()
        zenodo = json.loads((output_dir / "zenodo_metadata.json").read_text())
        self_citation = (output_dir / "self_citation.bib").read_text()
        assert cfg["paper"]["title"] in cff_body
        assert cfg["paper"]["version"] in cff_body
        cff = yaml.safe_load(cff_body)
        pub = cfg["publication"]
        assert cff["version"] == zenodo["metadata"]["version"] == cfg["paper"]["version"]
        assert pub["repository_url"] in cff_body
        assert pub["archived_manuscript"] == {"version": "1.0.0", "doi": "10.5281/zenodo.20286171"}
        assert pub["archived_manuscript"]["doi"] not in cff_body + self_citation + json.dumps(zenodo)
        if pub.get("release_status") == "unreleased":
            assert not {"doi", "date-released"}.intersection(cff)
            assert not {"doi", "publication_date"}.intersection(zenodo["metadata"])
            assert "doi =" not in self_citation
        else:
            assert cff["doi"] == zenodo["metadata"]["doi"] == pub["doi"]
            assert cff["date-released"] == zenodo["metadata"]["publication_date"] == pub["date_released"]
        assert cfg["publication"]["repository_url"] in zenodo["metadata"]["description"]
        assert cfg["publication"]["repository_url"] in self_citation


def test_strict_rejects_stale_publication(tmp_path: Path, project_root: Path) -> None:
    import yaml

    from src.pipeline import run_pipeline

    for directory in ("docs/manuscript", "data"):
        shutil.copytree(project_root / directory, tmp_path / directory)
    config_file = tmp_path / "docs/manuscript/config.yaml"
    config = yaml.safe_load(config_file.read_text())
    config["publication"]["doi"] = config["publication"]["archived_manuscript"]["doi"]
    config_file.write_text(yaml.safe_dump(config))
    output = tmp_path / "output"
    output.mkdir()
    names = ("CITATION.cff", "zenodo_metadata.json", "self_citation.bib")
    for name in (*names, "notes.txt"):
        (output / name).write_text("earlier " + name)

    assert run_pipeline(strict=True, project_root=tmp_path) == 1
    report = json.loads((output / "pipeline_report.json").read_text())
    assert report["figures_ok"] and report["checks_passed"] == report["checks_total"]
    assert not report["publishing_ok"] and "unreleased" in report["publishing_error"]
    stale, = output.glob(".stale-publication-*")
    for name in names:
        assert not (output / name).exists()
        assert (stale / name).read_text() == "earlier " + name
    assert (output / "notes.txt").read_text() == "earlier notes.txt"


def test_pipeline_refuses_linked_output(tmp_path: Path, manuscript_dir: Path) -> None:
    from src.pipeline import run_pipeline

    external = tmp_path / "elsewhere"
    external.mkdir()
    (external / "CITATION.cff").write_text("preserve")
    (tmp_path / "output").symlink_to(external, target_is_directory=True)
    assert run_pipeline(strict=True, project_root=tmp_path, config_path=manuscript_dir / "config.yaml") == 1
    assert (external / "CITATION.cff").read_text() == "preserve"
    assert list(external.iterdir()) == [external / "CITATION.cff"]


class TestPDFProvenance:
    """If the combined PDF was rendered upstream, validate it matches the manuscript shape."""

    def test_pdf_has_valid_header_and_size(self) -> None:
        pdf = _PROJECT_DIR / "output" / "pdf" / "crescent_city_combined.pdf"
        if not pdf.exists():
            return  # rendering stage not run in this context
        with pdf.open("rb") as stream:
            assert stream.read(8).startswith(b"%PDF-"), "Not a PDF"
        size = pdf.stat().st_size
        assert size > 1_000_000, f"PDF unexpectedly small: {size} bytes"

    def test_rendered_pdf_page_count_and_sample_pages(self, tmp_path: Path) -> None:
        """Read the document page count and rasterize a sample with Poppler."""
        pdf = _PROJECT_DIR / "output" / "pdf" / "crescent_city_combined.pdf"
        pdfinfo = shutil.which("pdfinfo")
        if not pdf.exists() or not pdfinfo:
            return

        info = subprocess.run([pdfinfo, str(pdf)], capture_output=True, text=True, timeout=30)
        assert info.returncode == 0, info.stderr[-300:]
        page_match = re.search(r"^Pages:\s+(\d+)", info.stdout, re.M)
        assert page_match, info.stdout
        page_count = int(page_match.group(1))
        assert 60 <= page_count <= 250, f"PDF page count {page_count} outside band [60, 250]"

        pdftoppm = shutil.which("pdftoppm")
        if not pdftoppm:
            return
        from PIL import Image

        for page in (1, min(8, page_count), min(24, page_count)):
            prefix = tmp_path / f"page_{page}"
            result = subprocess.run(
                [
                    pdftoppm,
                    "-f",
                    str(page),
                    "-l",
                    str(page),
                    "-png",
                    "-singlefile",
                    str(pdf),
                    str(prefix),
                ],
                capture_output=True,
                text=True,
                timeout=60,
            )
            assert result.returncode == 0, result.stderr[-300:]
            image_path = prefix.with_suffix(".png")
            assert image_path.exists(), f"pdftoppm did not write {image_path}"
            image = Image.open(image_path).convert("L")
            histogram = image.histogram()
            nonwhite = sum(count for value, count in enumerate(histogram) if value < 250)
            total = image.width * image.height
            assert nonwhite / total > 0.005, f"PDF page {page} rasterized nearly blank"
