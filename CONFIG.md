# Configuration

Everything buy-me-a-car reads from its private companion. The schema is [config.schema.json](config.schema.json); the blocks below are generated from it, the storage contract and the migrations, and the prose around them covers workflows.

To upgrade a companion after a release, run `python skills/orchestrator/scripts/config_cli.py migrate`, read the plan, then rerun it with `--apply` and commit in the companion.

Configuration here is only what holds across purchases: how PDFs are printed. Everything about one
purchase (criteria, captures, quotes, report inputs) is DATA in the companion's `data/` tree, laid
out in [storage.contract.json](storage.contract.json) and described in [DATA.md](DATA.md). A fresh
companion needs no value: every field has a default, so `init` and `doctor` are the whole setup.

Upgrading a companion written before schema 1 (releases up to v1.0.1) is one reviewed migration.
Stop any session that writes to the companion, commit or discard its pending changes, then run
`migrate` without and with `--apply --previous-release v1.0.1`. The plan moves the fee-source
captures from `.firecrawl/` at the companion root to `data/fee-sources/`, joins a nested
`data/data/eval/` into `data/eval/` (rewriting matching retention entries), and writes the stamp.
A move whose target already exists stops the apply; nothing is merged.

## First Setup

<!-- generated:config-setup -->
Discovery: `--config-dir`, then `BUY_ME_A_CAR_CONFIG`, then `BUY_ME_A_CAR_DATA_DIR` when it ends in `data`, then a proven sibling `buy-me-a-car-config`.

```bash
python skills/orchestrator/scripts/config_cli.py init --config-dir <private-clone>
python skills/orchestrator/scripts/config_cli.py doctor
```
<!-- /generated:config-setup -->

## Documents

<!-- generated:config-documents -->
| Document | Path | Shape | Activity |
|---|---|---|---|
| `settings` | `config/settings.json` | single | always active |
<!-- /generated:config-documents -->

## Fields

<!-- generated:config-fields -->
### `settings`

| Pointer | Type | Default | Scope | Override | Description |
|---|---|---|---|---|---|
| `/render` | group | always active | | | How buyer research reports and dossiers are printed to PDF. |
| `/render/pdf_timeout_seconds` | number | `60` | per-machine | `--pdf-timeout` | Seconds the PDF renderer may run before the attempt fails and any existing PDF is kept. |
| `/render/browser` | string or null | `null` | per-machine | `CHROME_BIN` | Chromium-family browser executable that prints PDFs. Null or empty probes the usual Chrome, Edge, Brave, Vivaldi and Chromium locations and PATH, then falls back to wkhtmltopdf. Path: external. |

- `/render/browser`: A named path that is not a file stops the render instead of probing, so a typo never silently selects another browser. scripts/generate_dossier.py, scripts/generate_research_report.py and tools/doctor.py read it. Synthetic example: `"/usr/bin/chromium"`.
<!-- /generated:config-fields -->

## Assets

<!-- generated:config-assets -->
No assets are declared.
<!-- /generated:config-assets -->

## Secrets

<!-- generated:config-secrets -->
No secrets are declared.
<!-- /generated:config-secrets -->

## Environment

<!-- generated:config-env -->
| Variable | Type | Description |
|---|---|---|
| `BUY_ME_A_CAR_DATA_DIR` | string | Selects the companion's data directory directly; it must be the data child of a private companion. BUY_ME_A_CAR_CONFIG is the usual selector. |
<!-- /generated:config-env -->

## Versions

<!-- generated:config-versions -->
- Schema 1 (transform): Adopt config.schema.json; PDF settings come from settings /render, fee-source captures move from .firecrawl/ to data/fee-sources/, and the nested data/data/eval joins data/eval.
<!-- /generated:config-versions -->
