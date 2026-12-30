# crescent_city

<p align="center">
  <a href="https://doi.org/10.5281/zenodo.20286171"><img alt="Digital Object Identifier (DOI), archival record: 10.5281/zenodo.20286171" src="https://zenodo.org/badge/DOI/10.5281/zenodo.20286171.svg"></a>
  <a href="LICENSE"><img alt="License: Apache-2.0" src="https://img.shields.io/badge/license-Apache--2.0-blue"></a>
  <img alt="Requires Python 3.11 or newer" src="https://img.shields.io/badge/python-3.11%2B-3776AB?logo=python&logoColor=white">
</p>

A comprehensive, reproducible scholarly history of **Crescent City,
California** — from twelve generations of Tolowa Dee-ni' habitation
through the genocidal settlement era, the 130-year industrial timber
and fishing economy, the 1964 Alaska tsunami that destroyed the
downtown, and into the present condition of a community of roughly
6,400 residents (2026 estimate; 6,673 at the 2020 Census), including
prison group quarters, living on the locked
southern segment of the **Cascadia subduction zone**.

The manuscript spans **46 topical chapters** in four Parts on **Space, Time,
People, and Ideas**. The 59 renderable sections also include the abstract,
introduction, four Part openers, timeline, methodology, reproducibility
chapter, references, and three appendices. It includes **25 reproducible
figures** (count = `len(FIGURE_REGISTRY)` in `src/figures.py`), a curated
BibTeX bibliography validated during each build, and a typeset PDF
rendered via Pandoc + XeLaTeX + pandoc-crossref.

Built on the
[Research Project Template](https://github.com/docxology/template) using
`infrastructure/prose/` for editorial quality checks,
`infrastructure/reference/` for bibliography validation, and
`infrastructure/rendering/` for PDF assembly.

The public source is available at
[`docxology/crescent_city`](https://github.com/docxology/crescent_city).
The development version is `2026.12.29`. Cite the [archived v1.0.0 edition](https://doi.org/10.5281/zenodo.20286171)
for the published manuscript. The [API index](docs/api/index.md) documents
the command options and Python entry points.

## Orientation (for a cold-starting agent or reader)

| Question | Authoritative answer | Verify with |
|---|---|---|
| What is this? | This README + [AGENTS.md](AGENTS.md) (agent contract) | read both first |
| Current state? | [docs/manuscript/MANUSCRIPT_STATUS.md](docs/manuscript/MANUSCRIPT_STATUS.md) — the single status surface | read it, don't assume |
| What's next? | [TODO.md](TODO.md) — the single backlog; do not scan git log for intent | read its Major section |
| Revision history? | [CHANGELOG.md](CHANGELOG.md) — newest entries first | read newest entries |
| Primary verification? | [Pinned clean-checkout build](docs/quickstart.md) | Run the source suite and strict pipeline in the pinned project environment. |

## Quick Start

For reading, start with the [manuscript index](docs/manuscript/README.md) and the [source and provenance guide](docs/sources_provenance_ethics.md). The build guide below is for reproducing the local edition.

Follow the [pinned clean-checkout build](docs/quickstart.md) for the
source tests, figures, manuscript hydration and renderer. The
[documentation index](docs/README.md) covers sources, evidence and
release validation.

## Manuscript Scope

The table of contents is organized around nested systems and emergence:
each Part asks a different question about the same place, then links
outward to the other Parts where the systems interact.

| Block | Sections | Subject |
|---|---|---|
| Front matter | Abstract; introduction | Setting and research questions |
| Part I — Space | Earth systems; Cascadia margin; sea level; Smith River ecology; redwood parks; oil spill risk; seawall engineering; housing; transportation | Physical and built settings from plate boundary to townsite |
| Part II — Time | Archaeology; contact; first American decade; gold rush; lumber; logging technology; fishing; railroad; economic history; agriculture; 1964 tsunami; tsunami in Pacific-wide warning policy; Tōhoku; wildfire; recent currents | Long chronology, path dependence, extraction, disaster, and adaptation |
| Part III — People | Tolowa Dee-ni'; Nee-dash; neighboring tribal nations; immigrant communities; governance; county institutions; military; World War II; education; religion; demographics; healthcare and social services | Communities, institutions, sovereignty, migration, and public life |
| Part IV — Ideas | Zoning; resilience; Klamath dam removal; Jefferson; modern economy; culture; arts; tourism; Klamath Knot; conclusion; timeline; methodology; reproducibility | Rules, meanings, restoration, memory, political imagination, and evidence |

Plus appendices: **A1 Figure Catalog**, **A2 Glossary**, **A3 Quadruplicate companion**.

## Figures (25)

Every figure is generated deterministically by a Python plotter
registered in `src/figures.py`. The complete catalog lives in the
[manuscript appendix](docs/manuscript/A1_figure_catalogue.md); the
following table is the operational reference:

| # | Function | Topic |
|---|---|---|
| 1 | `plot_section_word_counts` | Manuscript word count per section |
| 2 | `plot_readability_metrics` | FRE and FKGL per section |
| 3 | `plot_citation_density` | Citations per 1,000 words |
| 4 | `plot_nested_systems_map` | Space–Time–People–Ideas systems architecture |
| 5 | `plot_population_trend` | Population 1850–2026 |
| 6 | `plot_economic_sectors` | Employment by sector 1990–2020 |
| 7 | `plot_extraction_decline` | Lumber and fishing employment 1880–2020 |
| 8 | `plot_tsunami_timeline` | Recorded tsunamis 1700–2022 |
| 9 | `plot_disaster_impact` | Tsunami death-toll comparison |
| 10 | `plot_tsunami_inundation_diagram` | 1964 four-wave sequence |
| 11 | `plot_historical_timeline` | Two-century event chronology |
| 12 | `plot_regional_map` | Del Norte County reference map |
| 13 | `plot_tolowa_villages_map` | Non-coordinate Tolowa public place relationships |
| 14 | `plot_redwood_decline_chart` | Old-growth coast redwood 1850–2025 |
| 15 | `plot_cascadia_paleoseismology` | 10,000-year Cascadia turbidite record |
| 16 | `plot_jefferson_map` | State of Jefferson territory |
| 17 | `plot_climograph` | Monthly temperature, precipitation, wet days |
| 18 | `plot_harbor_timeline` | Harbor engineering and disaster events |
| 19 | `plot_currents_timeline` | Domain-stratified 2024–2026 civic events |
| 20 | `plot_sea_level_scenarios` | Sea-level evidence classes and planning ranges |
| 21 | `plot_smith_river_protection` | Smith River Wild and Scenic protection miles |
| 22 | `plot_housing_pipeline` | 2024–2026 affordable-housing pipeline |
| 23 | `plot_last_chance_grade_profile` | Last Chance Grade tunnel and repair metrics |
| 24 | `plot_archaeology_evidence_ladder` | Archaeological evidence classes without site disclosure |
| 25 | `plot_rural_health_access_network` | Rural health and transfer-service network |

## Architecture

```
crescent_city/                   # Repository root
|-- docs/manuscript/              # Numbered Markdown sources + appendices + references.bib
|   |-- 00_abstract.md ... 73_reproducibility.md
|   |-- A1_figure_catalogue.md     # Per-figure catalog
|   |-- A2_glossary.md             # Technical-term glossary
|   |-- config.yaml                # Editorial-policy knobs
|   |-- preamble.md                # LaTeX preamble (xelatex)
|   |-- references.bib             # Curated BibTeX bibliography
|   `-- SYNTAX.md                  # Pandoc citation conventions
|-- src/                     # Domain Python package
|   |-- config.py            # Typed YAML loader
|   |-- pipeline.py          # Read -> analyze -> cross-check
|   |-- figures.py           # 25-figure public API + registry
|   |-- _figures/            # Plotter submodules
|   |   |-- _style.py            # Wong 2011 palette + rcParams
|   |   |-- _io.py               # PNG+SVG persistence helper
|   |   |-- manuscript_metrics.py
|   |   |-- systems.py
|   |   |-- demographics.py
|   |   |-- tsunami.py
|   |   |-- history.py
|   |   |-- cartography.py
|   |   |-- conservation.py
|   |   |-- geophysics.py
|   |   |-- political_geography.py
|   |   |-- climate.py
|   |   |-- harbor_history.py
|   |   |-- ecology.py
|   |   |-- community_systems.py
|   |   `-- currents.py
|   |-- manuscript_variables.py
|   |-- checks.py
|   |-- publishing.py
|   `-- report.py
|-- scripts/                 # Thin orchestrators
|   |-- run_history_pipeline.py
|   |-- y_generate_history_figures.py
|   `-- z_generate_manuscript_variables.py
|-- tests/                   # pytest suite, no mocks
|-- data/                    # CSV / JSON / YAML inputs with source metadata
|   |-- population_data.csv
|   |-- economic_sectors.csv
|   |-- climate_normals_1991_2020.csv
|   |-- tsunami_events.csv
|   |-- historical_events.json      # Event chronology with source keys + audit metadata
|   |-- currents_categories.yaml
|   `-- ...
`-- output/                  # Regeneratable; ignored by git
    |-- figures/             # 25 x {PNG, SVG}
    |-- pdf/                 # crescent_city_combined.pdf
    `-- *.json, *.md
```

### Package map

Generated on 2026-11-12 from the `import` statements under `src/`. An arrow from A to B means code in A imports B; arrows already implied by a longer path are left out, so the picture shows layering rather than every edge. It shows 7 of the package's 9 top-level parts: the largest ones that import or are imported by others.

```mermaid
flowchart LR
    accTitle: Internal dependency map of the src package in crescent_city
    accDescr: Generated from import statements in src. Each box is a subpackage or module of the package; an arrow from A to B means code in A imports B; arrows already implied by a longer path are omitted. Most-imported: checks, config, figures.
    n__figures["_figures/"]
    n_figures["figures.py"]
    n_pipeline["pipeline.py"]
    n_publishing["publishing.py"]
    n_report["report.py"]
    n_config["config.py"]
    n_checks["checks.py"]
    n_figures --> n__figures
    n_pipeline --> n_config
    n_pipeline --> n_figures
    n_pipeline --> n_report
    n_pipeline --> n_publishing
    n_report --> n_checks
```

## Directory-Level Documentation

Every authored directory has a concise public `README.md` and an
agent-facing `AGENTS.md` contract.

| Directory | README | Agent guide |
|---|---|---|
| `data/` | [data/README.md](data/README.md) | [data/AGENTS.md](data/AGENTS.md) |
| `docs/` | [docs/README.md](docs/README.md) | [docs/AGENTS.md](docs/AGENTS.md) |
| `docs/manuscript/` | [docs/manuscript/README.md](docs/manuscript/README.md) | [docs/manuscript/AGENTS.md](docs/manuscript/AGENTS.md) |
| `scripts/` | [scripts/README.md](scripts/README.md) | [scripts/AGENTS.md](scripts/AGENTS.md) |
| `src/` | [src/README.md](src/README.md) | [src/AGENTS.md](src/AGENTS.md) |
| `src/_figures/` | [src/_figures/README.md](src/_figures/README.md) | [src/_figures/AGENTS.md](src/_figures/AGENTS.md) |
| `tests/` | [tests/README.md](tests/README.md) | [tests/AGENTS.md](tests/AGENTS.md) |

## Configuration

Every editorial-policy knob lives in `docs/manuscript/config.yaml`:

| Section | Key | Default | Meaning |
|---|---|---|---|
| `prose` | `target_grade_level_min` / `_max` | `12.0 / 20.0` | Acceptable Flesch-Kincaid Grade Level band |
| `prose` | `long_sentence_threshold` | `35` | Words per sentence above which sentences are flagged |
| `prose` | `citation_density_min_per_1000` | `3.0` | Minimum raw Pandoc citation occurrences per 1000 words (multi-key groups expanded, cross-references excluded) |
| `prose` | `require_h1_per_section` | `false` | Part files use H1 and chapter files use H2; cross-reference tests enforce anchors |
| `prose` | `forbid_skipped_levels` | `true` | Heading levels must be contiguous |
| `bibliography` | `references_path` | `docs/manuscript/references.bib` | Path to BibTeX file |
| `bibliography` | `fail_on_missing` | `true` | Fail if a cited `[@key]` is not in the bib |
| `bibliography` | `fail_on_unused` | `true` | Uncited entries must be listed as audited `reserve_keys` |

## Reproducibility Contract

The pipeline is governed by three commitments:

1. **Determinism** — identical inputs produce byte-identical SVG
   outputs (the canonical format the test suite hashes). Each figure
   pass also writes `output/figures/figure_manifest.json`, recording
   figure metadata, source data inputs, source freshness, reader risk,
   long descriptions, and PNG/SVG SHA-256 hashes without timestamps.
   Companion PNGs are visually identical but their
   bytes may differ across `matplotlib`/`libpng` versions due to
   embedded metadata; rely on SVG when bit-for-bit reproduction matters.
2. **Self-containment** — the pipeline runs offline after the project and
   Template environments, pronunciation dictionary, and rendering tools
   are installed using the [pinned build guide](docs/quickstart.md).
3. **Transparency** — every figure, every cited number, and every
   pipeline gate is traceable to its source through the manuscript
   figure catalog appendix.

The test suite validates:

- 25 figures are produced; each has a matching SVG sibling and
  exceeds 5 KB
- The figure manifest records all 25 registry entries, declared data
  inputs, evidence classes, provenance fields, long descriptions, and
  output hashes
- The `FIGURE_REGISTRY` matches `generate_all_figures` exactly
- Every plotter's signature matches its declared `needs_manuscript` flag
- The pipeline report records `figures_generated >= 25`
- The figure manifest records declared inputs, extracted BibTeX source
  keys, and SHA-256 hashes for generated PNG/SVG siblings
- Prose emphasis uses italics; bold is reserved for the structural
  *At a glance* / *Linked sections* callout labels in the four Part
  overviews (a documented convention, not a test-enforced gate)
- All `[@sec:X]` cross-references resolve to defined anchors
- All `[@key]` citations resolve in `references.bib`
- Current-event rows carry audit dates, source tiers, refresh triggers,
  and scheduled-row handling so volatile claims are visibly maintained

Passing tests means the project is structurally reproducible and
source-linked. It does not mean every historical claim has been
independently reverified; high-risk and current-status claims still need
the [claim-ledger and source-refresh workflow](docs/claim_ledger.md)
before publication. That ledger also records the reserve-source audit:
future uncited BibTeX entries should be cited, explicitly reserved in
`docs/manuscript/config.yaml`, or removed.

For source-tier definitions, sensitive-material boundaries, environment
reproduction, release versioning, audit limits, accessibility checks, and
data-QA scope, use the expanded documentation set under `docs/`.

## Testing

```bash
PYTHONPATH=. uv run pytest tests/ -v
```

All tests are offline; no mocks. The test suite uses real prose,
real BibTeX files, real `tmp_path` directories, real subprocess
invocation of the orchestrator scripts, and real figure generation
into temporary directories.

## See Also

* [`AGENTS.md`](AGENTS.md) — agent-oriented walkthrough
* [`docs/README.md`](docs/README.md) — project documentation map
* [`docs/data_dictionary.md`](docs/data_dictionary.md) — data files, schemas, provenance fields, and update risk
* [`docs/sources_provenance_ethics.md`](docs/sources_provenance_ethics.md) — source tiers, provenance, reuse, and sensitive-material boundaries
* [`docs/data_validation_qa.md`](docs/data_validation_qa.md) — executable data checks and QA boundaries
* [`docs/figure_maintenance.md`](docs/figure_maintenance.md) — figure registry and caption maintenance
* [`docs/manuscript_authoring.md`](docs/manuscript_authoring.md) — manuscript editing workflow and evidence language
* [`docs/testing_and_quality.md`](docs/testing_and_quality.md) — test matrix and green-build semantics
* [`docs/environment_reproducibility.md`](docs/environment_reproducibility.md) — toolchain, reproduction commands, and determinism boundary
* [`docs/claim_ledger.md`](docs/claim_ledger.md) — high-risk claim refresh calendar and reserve-source audit
* [`docs/audit_trail_limitations.md`](docs/audit_trail_limitations.md) — audit map, build limits, and revision templates
* [`docs/accessibility_reader_experience.md`](docs/accessibility_reader_experience.md) — reader-facing format and figure accessibility checks
* [`docs/release_archival_versioning.md`](docs/release_archival_versioning.md) — release artifacts, versioning, DOI flow, and corrections
* [`CHANGELOG.md`](CHANGELOG.md) — editorial revision history
* [`docs/manuscript/SYNTAX.md`](docs/manuscript/SYNTAX.md) — Pandoc citation conventions
* [`docs/manuscript/A1_figure_catalogue.md`](docs/manuscript/A1_figure_catalogue.md) — per-figure catalog
* [`docs/manuscript/A2_glossary.md`](docs/manuscript/A2_glossary.md) — technical-term glossary
* [`docs/architecture.md`](docs/architecture.md) — module dependency graph
* [`infrastructure/prose/SKILL.md`](https://github.com/docxology/template/blob/main/infrastructure/prose/SKILL.md) — prose-analysis API
* [`infrastructure/reference/SKILL.md`](https://github.com/docxology/template/blob/main/infrastructure/reference/SKILL.md) — bibliography validation API
* [`infrastructure/rendering/SKILL.md`](https://github.com/docxology/template/blob/main/infrastructure/rendering/SKILL.md) — PDF rendering API

## License

License terms are path-specific:

- **Source code** (`src/`, `scripts/`, `tests/`, `pyproject.toml`): Apache License 2.0 — see [`LICENSE`](LICENSE).
- **Manuscript text, documentation prose, and rendered scholarly artifacts**: Creative Commons Attribution 4.0 International — see [`LICENSE-CC-BY-4.0`](LICENSE-CC-BY-4.0).
- **Data files** (`data/`): public domain or released under open-data licenses from their originating federal and California state agencies (U.S. Census Bureau, USGS, NOAA, NPS, CDFW, OPC, Caltrans, CDCR), as recorded by per-file provenance in [`data/README.md`](data/README.md).

## Acknowledgments

The manuscript draws on the institutional memory of the **Del Norte
County Historical Society**, the **Tolowa Dee-ni' Nation**, the
**Redwood Coast Tsunami Work Group at Cal Poly Humboldt**, the
**Save the Redwoods League**, **Jefferson Public Radio**, and the
generations of researchers, ethnographers, geologists, fishers,
mill workers, and community members whose written and oral records
make a synthesis of this depth possible.
