# Private Purchase Data

Real criteria, captures, quotes, inbox state, reports, feedback and research-run receipts live only
in a separate PRIVATE companion Git repository, never in this one. The companion layout, with each
artifact's producer, consumer, schema, recovery method and retention class, is
[storage.contract.json](storage.contract.json); its paths are relative to the companion root, and
runtime records sit under `data/`.

## Initialize

1. Create a PRIVATE remote first, then clone it outside this worktree and create its `data`
   directory. Never put real records in it before the remote is private.
2. Point one selector at it and check the destination without writing a record:

   ```sh
   export BUY_ME_A_CAR_CONFIG="<private-companion-root>"
   python skills/orchestrator/scripts/config_cli.py init --config-dir "<private-companion-root>"
   python tools/runtime_paths.py --write
   python tools/doctor.py --private
   ```

   `init` writes the configuration stamp; settings are optional and described in
   [CONFIG.md](CONFIG.md).

   In PowerShell, use `$env:BUY_ME_A_CAR_CONFIG = "<private-companion-root>"`.
3. Resolve each record's path before creating it, for example
   `python tools/runtime_paths.py cycles/<cycle-id>/criteria.md --write`. The path is relative to
   the companion's `data` directory. Run browser and scraping captures from the private cycle
   directory too.

## Selection and Switching

The first nonempty selector wins:

1. `BUY_ME_A_CAR_DATA_DIR`: the companion's `data` child exactly.
2. `BUY_ME_A_CAR_CONFIG`: the companion root.
3. A sibling `buy-me-a-car-config` found by the installed `fleet_guards` resolver.

A selected path that is missing fails; resolution never drops to a lower-priority location or to
this repository. To switch companions, clear the higher-priority selector first
(`unset BUY_ME_A_CAR_DATA_DIR`, or `Remove-Item Env:BUY_ME_A_CAR_DATA_DIR` in PowerShell), set the
new one, and rerun the two checks above.

## Reads Degrade, Writes Fail

A read without a companion reports `UNINITIALIZED` and exits cleanly. A write without one raises an
error with the setup steps. Writes are checked by path only: the destination must stay inside
`<companion>/data`, outside this source tree, with no traversal, escaping links, `.git` components
or nested repositories. The runtime does not query repository visibility; keeping the companion
PRIVATE is enforced at commit time by the fleet-guards checks this repository's `.githooks` run.

## Retention

The register is `data/retention.json`, one current document following
[tools/storage-retention.schema.json](tools/storage-retention.schema.json), with DATA-relative
paths. List active runs, rollback dependencies and selected final evidence under `protected_paths`;
a retirement entry needs completed work, released dependencies and a concrete reason. Stop writers,
preview with `python -m tools.storage_retention`, then apply the reviewed plan with `--apply`.

The tool refuses unknown paths, links, core artifacts and changed plans, never rewrites event logs,
and never prints payloads. Restore retired bytes from the entry's `source_commit` in the companion
history; keep that commit reachable.

Generated-area admission refuses further writes once usage reaches 2,000 files or 128 MiB. Core
purchase records, final reports and their source evidence are never evicted to make room; review
completed work and its recovery obligations before reclaiming space.

Final buyer reports keep their HTML, PDF, structured input, validation and the unique evidence they
cite, even when a report was built for a synthetic acceptance case. Fee-source captures under
`data/fee-sources/` back the state fee citations; retention does not make them current, so check their
age before relying on them. Research-run receipts under `data/research-runs/` are rebuildable;
`data/eval/` and the other paths the contract marks retired accept no new writes.
