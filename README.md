# buy-me-a-car

Research and close a US car purchase with an agent: requirements, inventory, comparable out-the-door
costs, dealer replies, document review and close-day checks.

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Built with skill-smith](https://img.shields.io/badge/Built%20with-skill--smith-blueviolet?style=flat)](https://github.com/DaizeDong/skill-smith)

## What It Is

An agent skill package. The [orchestrator](skills/orchestrator/SKILL.md) (`buy-me-a-car`) runs a
buying cycle and delivers a private comparison and buyer research HTML/PDF after the first research
pass, before any written quote exists. Fifteen narrow helpers under [skills/](skills/) answer one job
each (OTD math, state fees, CARFAX review, CPO checks, lease versus cash, trade-in, payment, insurance,
inspection booking, dealer replies, inbox triage, dossiers, close day); each SKILL.md states its own
triggers. Why it behaves as it does (whole-cost comparison, the private ceiling, traceable evidence,
authorization before any outward action) is stated in the orchestrator's rules.

<p align="center">
  <a href="docs/diagrams/workflow-en.png"><img width="760" src="docs/diagrams/workflow-en.png" alt="Car purchase workflow: requirements, market research and initial report, optional quote and vehicle checks, then the buyer's decision to close, revise or pause."></a>
</p>

It is not a dealer, a broker or a source of current prices. It does not install mail access, a
background scheduler or a booking service; it uses what the host provides, and sending, booking or
paying needs the buyer's authorization for that action.

## Install

Requires Python 3.10+, Git, Chromium or Edge for PDFs, and local
[fleet-guards](https://github.com/DaizeDong/fleet-guards) and
[fleet-style](https://github.com/DaizeDong/fleet-style) checkouts named by
`git config --global fleet.guards` and `fleet.style`.

```sh
git clone https://github.com/DaizeDong/buy-me-a-car.git
cd buy-me-a-car
git config core.hooksPath .githooks
python -m pip install -r requirements.txt -e "$(git config --get fleet.guards)"
python tools/install.py            # preview
python tools/install.py --apply    # link all 16 skills under ~/.agents/skills (--target for another host)
python tools/doctor.py
```

Claude plugin hosts can instead load the repository through `.claude-plugin/plugin.json`. Start a
new agent session after installing.

## Private Storage

Real criteria, captures, quotes, inbox state, reports and feedback live only in a PRIVATE companion
Git repository, never in this one. Point one selector at it, then check the destination:

```sh
export BUY_ME_A_CAR_CONFIG="<private-companion-root>"   # or BUY_ME_A_CAR_DATA_DIR=<companion>/data
python tools/runtime_paths.py --write
```

The first nonempty selector wins (`BUY_ME_A_CAR_DATA_DIR`, then `BUY_ME_A_CAR_CONFIG`, then a sibling
`buy-me-a-car-config`); a selected path that is missing fails instead of falling back. Clear the
higher-priority selector before switching companions. Writes must land inside `<companion>/data`;
reads without a companion report `UNINITIALIZED`. The companion layout is
[storage.contract.json](storage.contract.json); retention is handled by
[`tools/storage_retention.py`](tools/storage_retention.py).

## Example

A synthetic Maryland dealer calculation with demonstration fees:

```sh
python skills/orchestrator/scripts/otd_calculator.py --state MD --sales 30000 --doc 800 --title 200 --reg 120.50 --forward --json
```

[examples/](examples/) holds nine generated, fictional scenarios (`python tools/make_fixtures.py`
regenerates them); they show expected behavior, not measured outcomes.

## Limits

- State data covers 50 states and DC, but verified calculation profiles are narrower and expire when
  their evidence is stale; unknown fields stay unknown.
- Inventory, incentives, CPO terms and fees are verified at use from their sources; a captured
  listing shows what was seen, not current availability.
- The buyer research renderer writes Chinese; dealer proposals have EN, CN and ES layouts; the
  dealer-email renderer writes ASCII English.
- Mail, scheduling, delivery and booking depend on host integrations and authorization.

## Acknowledgements and Citation

Built with [skill-smith](https://github.com/DaizeDong/skill-smith) (MIT); buy-me-a-car keeps its own [LICENSE](LICENSE). To cite buy-me-a-car, use [CITATION.cff](CITATION.cff) ("Cite this repository" on GitHub).

## License

MIT, see [LICENSE](LICENSE).
