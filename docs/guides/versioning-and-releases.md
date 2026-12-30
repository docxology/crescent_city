# Versioning and releases

The planned development version is `2026.12.29`. Use CalVer
`YYYY.MM.DD[.N]` for new work. Match the package in `pyproject.toml` and
`uv.lock`, the figure package's `__version__`, CodeMeta, `paper.version`,
the generated `CITATION.cff` and the first planned changelog entry.

For a draft, set `publication.release_status` to `unreleased`, leave
`publication.doi` and `publication.date_released` absent, and keep the
[archived manuscript](../releases/v1.0.0.md) in
`publication.archived_manuscript`. Run the [pinned pipeline](../quickstart.md)
and compare `output/CITATION.cff` with the root file. When changing the
version, refresh the tracked copy from this generated file.

See the [archive guide](../release_archival_versioning.md) for a future
release. Obtain maintainer authorization before tagging or depositing.
Preserve previous tags and assigned DOIs.
