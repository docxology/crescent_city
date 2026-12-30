# Crescent City interfaces

See the [API index](index.md) for flags, signatures and examples.
Maintain this reference alongside the CLI and package exports. From the
[pinned environment](../quickstart.md), run
`python -m pytest tests/test_documentation.py -q` to check local links,
public names and flags against the command's help output.

Crescent City builds a historical manuscript from local files. Its working
interfaces are the project commands, Python imports from the checkout,
structured inputs, and generated files for readers and publication.

| Interface | Input and output |
| --- | --- |
| [Project CLI](../../scripts/run_history_pipeline.py) | `--list` prints the steps. `--figures-only` generates figures without running prose or bibliography checks. The full command accepts `--strict`, `--project-root`, and `--config`. Relative config paths resolve against the selected project root. Use the [quickstart](../quickstart.md) to prepare the environment and run the command. |
| [Python entry points](../../src/__init__.py) | `src` reexports configuration, pipeline, figure generation, variables, and report helpers for use from the checkout. The [source guide](../../src/README.md) maps modules to their owners. |
| [Manuscript config](../../src/config.py) and [data files](../data_dictionary.md) | `load_project_config(path)` reads YAML into `ProjectConfig`. The pipeline defaults to `docs/manuscript/config.yaml`. Checked-in CSV, JSON, and YAML tables supply figure and manuscript evidence. |
| [Pipeline report](../../src/pipeline.py) | The full pipeline writes `output/pipeline_report.json` with check results, prose and citation metrics, and figure status. The review report goes to the configured path, which defaults to `output/review_report.md`. In strict mode failed checks, figure generation or publication metadata give exit status 1. Inspect the report when running without strict mode. |
| [Hydration and readers](../rendering_and_outputs.md) | The [variable generator](../../scripts/z_generate_manuscript_variables.py) writes `output/data/manuscript_variables.json` and prepares `output/manuscript/`. The pinned Template renderer consumes those prepared inputs to produce PDF, combined and per-section HTML, and slides. |
| [Publication metadata](../../src/publishing.py) | `write_publishing_artifacts(config, output_dir)` writes `CITATION.cff`, `zenodo_metadata.json`, and `self_citation.bib` to the supplied directory and returns their paths. These files are derived from the manuscript configuration. Follow the [archival guide](../release_archival_versioning.md) for publication and deposit evidence. |
