# Private Purchase Data

Real criteria, captures, quotes, inbox state, reports and feedback live only in a separate PRIVATE
companion Git repository, never in this one. [layout.json](layout.json) is the only definition of
what may live there: one tree, a description on every node, and code that asks for a node's address
instead of building paths.

## Layout

<!-- generated:layout -->
Generated from `layout.json`. Code asks for an address; the tree decides the path.

- `config/`: owner-written settings, never written by the skill
  - `settings.json` `settings`: Owner choices that hold across purchases, such as how PDFs are printed; overrides only, never copies of defaults (validated by `config.schema.json` document `settings`).
- `data/`: everything else the skill keeps
  - `cycles/{cycle}/` `cycles`: One folder per purchase, from requirements to close; kept after the purchase completes or is abandoned (protected).
    - `criteria/{revision}.md` `cycle-criteria`: Purchase criteria, one revision per material change (location, vehicle, payment, trade, budget, timeline or seller type); older revisions stay with their status.
    - `captures/` `cycle-captures`: Listings, pages, quotes, messages and documents exactly as captured, each with its source URL, observation date and hash.
    - `outreach/` `cycle-outreach`: Outreach tracker, negotiation prep, prepared drafts, and the authorization and provider receipt of every outward action (message, lead form, booking, deposit, purchase).
    - `feedback/{event}.md` `cycle-feedback`: One event per close, abort, material pivot or rule violation: phase, expected and observed behavior, source artifact and impact.
  - `dossiers/` `dossiers`: Delivered reports, one self-contained folder each (buyer research or dealer proposal): structured input, comparison, HTML, PDF, the evidence it cites and its validation (protected).
  - `inbox/` `inbox`: group.
    - `ledger.json` `inbox-ledger`: Mailbox ledger: stable account ID, cursor, every imported message and each draft operation with its state and receipt.
    - `exchange/` `inbox-exchange`: Provider pages handed in for import and draft operations handed out for export.
  - `fee-sources/` `fee-sources`: Official tax and fee sources captured for the shipped state fee data, with provenance; their age is checked before they are relied on.
- local, `%LOCALAPPDATA%/skill-local/buy-me-a-car-<id8>/`: losable caches, logs and scratch
  - `inbox-ledger.lock` `inbox-lock`: Lock held while the inbox ledger is updated; safe to delete when no session runs.
  - `browser/` `browser`: Browser profiles and automation output for captures; recreated per session, never evidence.
  - `scratch/` `scratch`: Downloads and intermediate render files; never evidence.

Skeleton: `.companion`, `.skill-config.json`, `README.md`, `.gitignore`.
<!-- /generated:layout -->

Each purchase is one cycle: its criteria revisions, the captures that back every claim, the outreach
record of every outward action with its authorization and receipt, and the feedback events. A report
that is delivered becomes one self-contained folder under `dossiers`, holding its structured input,
HTML, PDF, the evidence it cites and its validation, so it can be audited and rebuilt on its own.
Cycles and dossiers are protected: storage retirement never selects them, including after the
purchase completes.

Fee-source captures back the shipped state fee data. Keeping them does not make them current; check
their age before relying on them.

## Initialize

1. Create a PRIVATE remote first, then clone it outside this worktree. Never put real records in it
   before the remote is private.
2. Point the selector at it and check the destination without writing a record:

   ```sh
   export BUY_ME_A_CAR_CONFIG="<private-companion-root>"
   python skills/orchestrator/scripts/config_cli.py init --config-dir "<private-companion-root>"
   python tools/runtime_paths.py --write
   python tools/doctor.py --private
   ```

   `init` writes the configuration stamp; settings are optional and described in
   [CONFIG.md](CONFIG.md). In PowerShell, use `$env:BUY_ME_A_CAR_CONFIG = "<private-companion-root>"`.
3. Resolve each record by address before creating it, for example
   `python tools/runtime_paths.py cycle-criteria cycle=<cycle-id> revision=r1 --write`, or
   `python tools/runtime_paths.py cycle-captures cycle=<cycle-id> --sub <file> --write` inside a
   tree node. The command prints the path and creates its folder.

## Selection and Switching

The first nonempty selector wins:

1. `BUY_ME_A_CAR_CONFIG`: the companion root.
2. A sibling `buy-me-a-car-config` found by the installed `fleet_guards` resolver.

A selected path that is missing fails; resolution never drops to a lower-priority location or to
this repository. `BUY_ME_A_CAR_DATA_DIR` is retired and refused with a rename instruction. To switch
companions, set `BUY_ME_A_CAR_CONFIG` to the new root and rerun the two checks above.

## Reads Degrade, Writes Fail

A read without a companion reports `UNINITIALIZED` and exits cleanly. A write without one raises an
error with the setup steps. A path handed to a script (`--config`, `--output`, `--input`) is checked
against the layout: it must fall inside a node the skill writes, so a record outside the declared
places, a link that escapes the companion, or an owner-written file is refused. The runtime does not
query repository visibility; keeping the companion PRIVATE is enforced at commit time by the
fleet-guards checks this repository's `.githooks` run.

Machine-local files (the inbox ledger lock, browser profiles and scratch) live under
`%LOCALAPPDATA%/skill-local/`, outside the companion, and are safe to lose.

## Retiring Old Files

Retirement of inactive companion files goes through skill-smith's reviewed storage tool, which never
selects config, protected or machine-local nodes. Restore anything retired from the companion's Git
history.
