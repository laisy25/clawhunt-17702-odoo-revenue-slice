# Odoo 17.0 revenue allocation slice

A **bid-stage** Harbor 1.4 vertical slice built on the **real Odoo 17.0
Community** codebase, not on a synthetic ERP. It validates the Odoo +
PostgreSQL + Harbor test path before a finance middle-platform proposal is
submitted.

**Status.** This is this order's own pre-bid validation work. It is not the
final order deliverable and does not claim platform acceptance. The final task
is planned to extend this real baseline into a full revenue-contract addon
with amendments, approval, billing, catch-up, period-close protection and
reports.

## Real baseline

- Official image: `odoo:17.0@sha256:8779f8157ddcc37b84014c94646073f46fd4ad776b7a5d95fc3b0dc73a24a8fa`
- Odoo Server: `17.0-20260908`
- Odoo source commit: `79f4eb485e656f5e0cfd397b8da70765e77a0fbd`
- License: LGPL-3.0 (Odoo Community); the complete source is in the image at
  `/usr/lib/python3/dist-packages/odoo`. No Odoo source is modified or removed.
- Database: `postgres:15-alpine@sha256:9b8a3e9df409af98166c2faa940273f65a7a09fe4d5639c12027106aaaf3f8c1`
- The starter addon (`revenue_probe`) and the hidden test addon
  (`revenue_probe_tests`) are original LGPL-3.0 code written for this slice.

## Verified results

| Check | Result |
| --- | --- |
| `harbor run -p . -a oracle` | reward **1.0**, 7/7 hidden Odoo tests pass |
| `harbor run -p . -a nop` | reward **0.0**, 7 hidden tests error on `NotImplementedError` |
| Odoo public test | passes on the starter |
| Network isolation | verifier sees `NET_INTERFACES: lo` |
| Odoo + Postgres sidecar | one shared network namespace, no external network |

The verifier creates a fresh PostgreSQL database, installs the hidden addon,
runs only the hidden addon's `TransactionCase` tests with
`--test-tags /revenue_probe_tests`, and checks Odoo's exit code and
`0 failed, 0 error(s) of 7 tests`. Raw Harbor job directories are excluded
from this repository; sanitized logs and job-level results are in `evidence/`.

## Task in the slice

Implement `RevenueProbe.allocate(periods)` in
`/mnt/extra-addons/revenue_probe/models/revenue_probe.py`: split integer cents
evenly across periods with the division remainder in the last period; reject
empty periods and negative totals. The hidden addon tests remainders, even
splits, small amounts, zero, single period and invalid inputs.

## Why this slice exists

It proves that the final task can run on a real industrial project:

- the real Odoo 17.0 source tree and ORM are present;
- PostgreSQL is a real sidecar and tests run in the real Odoo test framework;
- the grader is an isolated hidden Odoo addon, not a Python toy harness;
- the environment is offline and reproducible from pinned digests;
- Odoo's own exit code and test-result lines are used, so a broken student
  addon cannot produce a false pass.

## Run it

```bash
harbor run -p . -a oracle
harbor run -p . -a nop
```

Local Docker (without Harbor):

```bash
docker compose up -d --build
docker compose exec main bash -lc \
  'export PGHOST=127.0.0.1 PGUSER=odoo PGPASSWORD=odoo; createdb verify 2>/dev/null || true; \
   odoo -d verify -i revenue_probe --test-enable --test-tags /revenue_probe \
   --stop-after-init --no-http --without-demo=all \
   --db_host=127.0.0.1 --db_user=odoo --db_password=odoo'
```

## License

- Our addon, hidden tests, scripts and container files: LGPL-3.0
  (`LICENSE`).
- Documents and task text: CC BY 4.0 (`LICENSE-DOCS.md`).
- Synthetic data: CC0.
- Upstream Odoo remains LGPL-3.0 with its own copyright; see
  `THIRD_PARTY_NOTICES.md` and `third_party/odoo/` (LICENSE, COPYRIGHT and the
  upstream `release.py` version/commit metadata).
- The PostgreSQL image remains under its own license; see
  `THIRD_PARTY_NOTICES.md`.
