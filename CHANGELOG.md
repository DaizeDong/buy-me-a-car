# Changelog

All notable changes to this project are documented here (Keep a Changelog style).

## [1.3.2] - 2026-12-04

### Fixed

- Refreshed the vendored config loader and CLI from skill-smith v4.2.1: `config_cli.py migrate` accepts a `*` pattern in the last segment of a `data_moves` source, and the loader marks nodes under a pinned data node so a pinned config document passes the config check.

## [1.3.1] - 2026-12-04

### Fixed
- `BUY_ME_A_CAR_DATA_DIR` is refused with a rename instruction to `BUY_ME_A_CAR_CONFIG`, as schema 2 requires; the vendored `skill_config.py` no longer honours it.

### Added
- `config_cli.py migrate --inventory-local` records this machine's untracked companion and machine-local files (path, size, sha256, never values) in `.git/skill-migrate/`; `--apply` also writes `plan.json`, pre-images and a progress log there; `--apply --local-only` moves the recorded files after another machine pulls a migrated companion; `--finish` deletes the workspace.

## [1.3.0] - 2026-12-04

### Changed
- The companion follows `layout.json`: one tree with a description on every node (`cycles/{cycle}/` with criteria revisions, captures, outreach and feedback; self-contained `dossiers/`; the inbox ledger and exchange; fee sources), replacing `storage.contract.json`. Code and docs resolve records by address: `python tools/runtime_paths.py <address> [name=value ...] [--sub REL] [--write]`.
- Paths handed to `generate_research_report.py`, `generate_dossier.py`, `email_policy.py` and `inbox_state.py` must fall inside a node the skill writes; anything else is refused.
- The inbox ledger is `data/inbox/ledger.json` and its lock is machine-local; `inbox_state.py --state` is removed.
- Config schema 2. Run `config_cli.py migrate`, then `--apply`, regenerate the companion README and commit in the companion. The migration writes `.gitignore` and `.companion`, renames `data/inbox/state.json` to `data/inbox/ledger.json`, and deletes `data/retention.json` and the old ledger lock.
- The vendored config loader is refreshed to v2.

### Removed
- `tools/storage_retention.py`, its schema, `retention.json.example` and the generated-area admission check: protection is now the `protect` attribute of the `cycles` and `dossiers` nodes, and retirement goes through skill-smith's storage tool.
- `BUY_ME_A_CAR_DATA_DIR`; `BUY_ME_A_CAR_CONFIG` is the only selector.

## [1.2.0] - 2026-12-02

### Added
- README_CN.md and PHILOSOPHY_CN.md, full Simplified Chinese copies; README and PHILOSOPHY carry an English and Chinese switcher at the top.
- `.skill-profile.json` records `creator_language` zh-CN and pairs PHILOSOPHY.md; the README documentation list is generated in both languages.

## [1.1.1] - 2026-12-02

### Fixed
- `tools/doctor.py` reads package versions from installed metadata instead of the deprecated `jsonschema.__version__`.
- The vendored config loader reads binary secret files losslessly.

## [1.1.0] - 2026-12-02

### Added
- `config.schema.json` declares the configuration up front: settings `/render/pdf_timeout_seconds` (default 60, `--pdf-timeout` for one run) and `/render/browser` (default null, probes installed browsers; `CHROME_BIN` overrides). CONFIG.md is generated from it.
- `skills/orchestrator/scripts/config_cli.py` initializes, inspects and migrates the private companion (`where`, `init`, `set`, `unset`, `show`, `doctor`, `migrate`); `skill_config.py` loads and validates settings.
- `settings.json.example` is a generated synthetic example of the settings document.

### Changed
- Config schema 1. Migrating a companion from v1.0.1 moves fee-source captures from `.firecrawl/` to `data/fee-sources/`, joins a nested `data/data/eval/` into `data/eval/`, and writes the `.skill-config.json` stamp; run `config_cli.py migrate`, then `--apply --previous-release v1.0.1`, and commit in the companion.
- Live PDF rendering needs a migrated companion; dossier `--pdf-timeout` now accepts values above zero through 300 seconds, as the research report already did.
- `jsonschema>=4.17` is a requirement; `tools/doctor.py` checks it.
- The selection record is `.skill-profile.json`; the README badge row is generated.

## [1.0.1] - 2026-12-02

### Added
- PHILOSOPHY.md states what the skill optimizes for, what it will not trade away, and the reason and rejected alternative behind each rule; the orchestrator's rules link to it.
- DATA.md covers initializing, selecting, switching and pruning the private companion; the README and orchestrator link to it.
- ROADMAP.md lists committed public work: more verified state OTD profiles, a mailbox adapter with a durable scheduler, structured inventory coverage, and translation and PDF layout review.
- examples/README.md explains the generated scenarios and how to regenerate and check them.

## [1.0.0] - 2026-12-01

### Changed
- A broad buying request delivers a private comparison and buyer research HTML/PDF after the first research pass, with zero written quotes and unknown costs shown; outward dealer proposals still require complete quotes.
- Real purchase records go only to a PRIVATE companion selected by `BUY_ME_A_CAR_DATA_DIR`, `BUY_ME_A_CAR_CONFIG` or a sibling `buy-me-a-car-config`, resolved through the installed `fleet_guards` resolver and checked by path; writes fail without one.
- OTD math uses decimal arithmetic and dated field evidence, supports CT, MD, MI, NC, NJ, NY, TX and VA dealer profiles, and refuses unsupported transactions instead of estimating.
- Dealer drafts keep the private ceiling separate from the authorized offer; inbox imports, cursors and draft receipts survive restarts without replaying uncertain actions.
- Dossiers validate amounts, quotes and source artifacts and verify fresh PDF output.
- `cpo-eligibility` reads program terms from each manufacturer's official CPO page at use and records the source and date.
- `ev-buyer-helper` states that federal clean-vehicle credits ended for vehicles acquired after 2025-09-30 and verifies state and utility incentives at use.
- The state fee dataset lives at `skills/orchestrator/scripts/state_fees.json` and renders one table in `reference/state_fees.md`; helpers link to it.
- Skill reference folders are named `reference/`; all 16 skill descriptions state trigger conditions only.
- `tools/install.py` links all 16 skills idempotently; `tools/doctor.py` reports local readiness.

### Removed
- The twelve per-brand CPO program snapshots, ROADMAP, README_CN, CONFIG.md, DATA.md, `config.contract.json`, the test suite and CI, and `mileage_adjustment.py`.

## [0.2.2] - 2026-05-19
### Changed
- docs: unify repo structure (Skill Repo Spec v1), philosophy-first README, bilingual top block, standardized badges.

### Added
- Multi-skill plugin: 1 orchestrator + 15 narrow sub-skills covering the full 9-phase pipeline (research -> outreach -> negotiate -> close).
- 50 US states + DC at fee-detail depth (34 web-verified); 16-brand CPO across 12 programs; 6 buyer paths incl. private-party.
- Trilingual surface (EN / CN / ES triggers; EN + CN dossier templates) with strict language-and-audience separation.
- `examples/` directory with 8 end-to-end worked scenarios.
