# Verification — crescent_city

Use the [pinned setup](quickstart.md) in a clean checkout and run the source suite and strict pipeline.

```bash
python -m pytest -q
python scripts/run_history_pipeline.py --strict
```

| Surface | Verified by |
| --- | --- |
| Tests | `python -m pytest -q` |
| Manuscript sources | files listed in `docs/manuscript/config.yaml` exist, are non-empty, and contain no unresolved placeholders |
| Documentation | `docs/` pages and local links resolve |
| Versioning | `2026.12.29` agrees across the package, lock, manuscript, citation, CodeMeta and planned changelog entry. Generated drafts carry no release DOI or publication date. |

## Failed publishing checks

If publishing metadata fails, the strict pipeline exits with status 1.
Inspect `publishing_ok` and `publishing_error` in `output/pipeline_report.json`.
The pipeline moves regular copies of the three publication files into
`output/.stale-publication-*/` for recovery. Linked files and unrelated
files stay in place. A linked output directory stops the pipeline.
If isolation fails, any earlier files may remain at their original paths.
Preserve earlier work separately and rebuild in a fresh directory before
distributing any outputs from a failed run.

## Expected results

Tests pass and the repository satisfies the required checks of
`docs/repository-standard.md`. Record exact command output when changing
results, figures, or manuscript claims.
