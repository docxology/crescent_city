# Crescent City API index

Work from the checkout root in the [pinned Python environment](../quickstart.md).
Set `TEMPLATE_REPO_ROOT` to the sibling Template checkout. The CLI and Python
functions read local files. Start with `--list` to inspect the workflow
without writing a report.

## Run the pipeline

```sh
.venv/bin/python scripts/run_history_pipeline.py --list
.venv/bin/python scripts/run_history_pipeline.py --strict
.venv/bin/python scripts/z_generate_manuscript_variables.py
```

The [command](../../scripts/run_history_pipeline.py) selects one mode. With
no options it analyzes prose and citations, generates figures, and writes
a review report. Use `--strict` for a machine-checkable result.

| Option | Effect |
| --- | --- |
| `--list` | Print the steps and figure count, then exit before loading the project config. |
| `--figures-only` | Generate figures without prose and bibliography checks. This takes precedence over `--strict`. |
| `--strict` | Exit with status 1 on failed checks, figure generation or publishing metadata. Without this flag the full command can still return 0 after reporting failures. |
| `--project-root PATH` | Select a checkout containing the manuscript, data and output directories. Defaults to the directory above the script. |
| `--config PATH` | Read an absolute path or one relative to the selected root. The default is `docs/manuscript/config.yaml`. |
| `-h`, `--help` | Print command usage and exit. |

Read `output/pipeline_report.json` for individual check results and
`output/review_report.md` for the default review. The last command uses
the report to prepare `output/manuscript/`. Follow the
[rendering guide](../rendering_and_outputs.md) to build and validate the
PDF and web pages from those files.

## Use the Python interfaces

The [package](../../src/__init__.py) reexports the following entry points.
This example reads the manuscript settings and inspects the registry
without generating figures.

```python
from pathlib import Path

from src import load_project_config
from src.figures import FIGURE_REGISTRY

config = load_project_config(Path("docs/manuscript/config.yaml"))
print(config.title, len(FIGURE_REGISTRY))
```

| Interface | Inputs and result |
| --- | --- |
| [`load_project_config(path)`](../../src/config.py) | Parse a YAML path into `ProjectConfig`. Use `ProjectConfig.from_dict(data)` for an existing mapping. |
| [`run_pipeline(strict=False, config_path=None, project_root=None)`](../../src/pipeline.py) | Execute the full command in process and return an integer exit status. `src.pipeline.run_figures_only(*, project_root=None, config_path=None)` selects the figure pass. |
| [`CheckResult(name, passed, message)`](../../src/checks.py) | One immutable check record with a string name, Boolean result and explanatory text. |
| [`generate_all_figures(manuscript_dir=None, output_dir=None, data_dir=None)`](../../src/figures.py) | Run `FIGURE_REGISTRY` in order and return PNG paths as strings. Defaults to `docs/manuscript/`, `output/figures/` and `data/`. See the [data dictionary](../data_dictionary.md) for source schemas. |
| [`compute_variables(report, config_title="")`](../../src/manuscript_variables.py) | Convert a Template `ManuscriptReport` into `ManuscriptVariables`. Use `to_dict()` to inspect the token map. |
| `substitute_in_text(text, variables)` | Return a string with known tokens replaced. |
| `write_variables(variables, manuscript_dir, output_dir)` | Refresh `output_dir/manuscript/` and return the written Markdown paths. The function removes stale Markdown there, so use a dedicated output directory. |
| [`write_review_report(output_path, *, title, manuscript_report, checks, include_per_file_table=True, include_outline=True, include_quality_flags=True, figures=None)`](../../src/report.py) | Write the Markdown review from a Template report, an iterable of check results and optional figure paths. Return the output path. |

### Draw one figure

Each [plotter](../../src/figures.py) takes `Path` arguments and returns
the PNG path. For example, call `plot_historical_timeline(out, data / "historical_events.json")`
with `out` set to a writable directory and `data = Path("data")`.

| Input | Functions |
| --- | --- |
| Manuscript and destination | `plot_section_word_counts(manuscript_dir, output_dir)`, `plot_readability_metrics(manuscript_dir, output_dir)`, `plot_citation_density(manuscript_dir, output_dir, *, citation_density_min_per_1000=None)` |
| Destination and optional source table | `plot_population_trend(output_dir, pop_csv=None)`, `plot_economic_sectors(output_dir, econ_csv=None)`, `plot_tsunami_timeline(output_dir, csv=None)`, `plot_disaster_impact(output_dir, csv=None)`, `plot_historical_timeline(output_dir, json_path=None)` |
| Destination for the systems diagram | `plot_nested_systems_map(output_dir)` |

## Inspect citation files

Import [`write_publishing_artifacts(config, output_dir, repository_url=None)`](../../src/publishing.py)
from `src.publishing`. Pass the raw YAML mapping so the function can read
publication fields. Its `PublishingArtifacts` result gives paths to
`CITATION.cff`, `zenodo_metadata.json` and `self_citation.bib`. These are
local files. See the [archival guide](../release_archival_versioning.md)
for the separate steps required for an authorized deposit.
