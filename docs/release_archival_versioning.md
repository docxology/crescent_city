# Release, Archival, And Versioning

This guide describes how to prepare a public Crescent City release and
how to archive the artifact without breaking provenance. It extends the
operational [publication_checklist.md](publication_checklist.md) with
versioning and deposit policy.

## Release Criteria

A public release candidate is ready only when all of these are true:

| Gate | Required evidence |
|---|---|
| Source freshness | [claim_ledger.md](claim_ledger.md) and [source_refresh_workflow.md](source_refresh_workflow.md) have been checked for volatile claims. |
| Project tests | The project test suite or targeted release subset passes. |
| Strict pipeline | `scripts/run_history_pipeline.py --strict` passes and writes current reports. |
| Render | `scripts/pipeline/stage_03_render.py --project working/crescent_city` succeeds from the template root. |
| Validation | `scripts/pipeline/stage_04_validate.py --project working/crescent_city` passes. |
| Copy-out | `scripts/pipeline/stage_05_copy.py --project working/crescent_city` creates the repository-level release folder. |
| Metadata | `CITATION.cff`, `zenodo_metadata.json`, and `self_citation.bib` are regenerated from `docs/manuscript/config.yaml`. |

Do not treat a green test run as a release by itself. Current public
records can change after tests pass.

## Version Source

The [manuscript configuration](manuscript/config.yaml) labels each current
build with `paper.version`. Development uses [calendar versions](guides/versioning-and-releases.md).
Use the calendar date of the new version, with a numeric revision for
multiple changes on one date. The [v1.0.0 archive](releases/v1.0.0.md)
retains its original version. Record substantive changes and corrections
in the changelog. A draft version or a successful render grants no
publication authority.

## Release Artifact Set

Archive the artifact set that a reader needs to inspect, cite, and
rebuild the release.

| Artifact | Path |
|---|---|
| Project-local PDF | `output/pdf/crescent_city_combined.pdf` |
| Repository-level PDF copy | `output/crescent_city/crescent_city_combined.pdf` |
| Combined HTML | `output/web/index.html` |
| Validation report | `output/reports/validation_report.md` |
| Project pipeline report | `output/pipeline_report.json` |
| Review report | `output/review_report.md` |
| Figure outputs | `output/figures/` |
| Citation metadata | `output/CITATION.cff` |
| Deposit metadata | `output/zenodo_metadata.json` |
| Self-citation | `output/self_citation.bib` |

Generated artifacts are archived for readers, but source truth remains in
the checked-in manuscript, data, code, tests, and documentation.

## DOI And Zenodo Flow

The DOI [10.5281/zenodo.20286171](https://doi.org/10.5281/zenodo.20286171)
identifies v1.0.0 in `publication.archived_manuscript`. Keep that identity
separate from the active metadata. The pipeline writes draft previews
without release identifiers or a publication date.

For an authorized new edition, preserve the old release record and use these steps.

1. Set `publication.release_status` to `released`. Confirm the new edition's
   own `publication.doi`, verified ISO `publication.date_released`,
   `publication.year` and `publication.repository_url`. A year alone
   cannot establish a release day.
2. Rerun the strict project pipeline so CFF, Zenodo metadata, and
   self-citation outputs are regenerated.
3. Render and validate the PDF so the title-page DOI path is current.
4. Recheck `output/CITATION.cff`, `output/zenodo_metadata.json`, and
   `output/self_citation.bib` for DOI and repository-url agreement.
5. Deposit the release artifact set.

If a DOI deposit is made before a tagged source release is public,
record the exact source snapshot used for the deposit in the release
notes.

## Checksums

For an archival handoff, compute checksums after validation and copy-out:

```bash
shasum -a 256 \
  output/pdf/crescent_city_combined.pdf \
  output/crescent_city/crescent_city_combined.pdf \
  output/CITATION.cff \
  output/zenodo_metadata.json \
  output/self_citation.bib
```

Store checksums in release notes or the deposit record. Do not edit
generated files after checksums are computed.

## Correction And Supersession Policy

Use this rule set after public sharing:

| Situation | Action |
|---|---|
| Broken link or typo | Correct source, rerun docs tests, and update release notes if the artifact was already shared. |
| Source correction changes a factual claim | Update data or prose, rerun targeted tests, rerender, increment patch version, and document the correction. |
| Current-event status changes | Treat it as a new source-refresh event, not an error in the prior release. |
| Sensitive material should be removed | Remove or generalize the material, rerun tests and render, increment patch or minor version, and document the ethical reason without repeating the sensitive detail. |
| DOI deposit superseded | Publish a new versioned deposit and link it to the prior record when the platform supports versioning. |

Never silently replace a public artifact after citation or deposit. Issue
a versioned correction so readers can reconcile citations and source
snapshots.
