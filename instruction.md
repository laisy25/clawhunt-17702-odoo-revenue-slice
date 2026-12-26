# Odoo 17.0 revenue allocation slice

## Environment

The container is built from the official **Odoo 17.0 Community** image
(`odoo:17.0`, source commit `79f4eb485e656f5e0cfd397b8da70765e77a0fbd`,
LGPL-3.0). The complete Odoo source tree is installed at
`/usr/lib/python3/dist-packages/odoo`; do not modify the upstream tree.

The only writable workspace for this task is the addon at
`/mnt/extra-addons/revenue_probe`. A PostgreSQL 15 sidecar is available at
`127.0.0.1:5432` (database user `odoo`, password `odoo`); the container has no
external network.

## Task

Implement `RevenueProbe.allocate(self, periods)` in
`/mnt/extra-addons/revenue_probe/models/revenue_probe.py`.

The method must:

1. reject an empty `periods` list with `ValueError`;
2. reject a negative `self.total_cents` with `ValueError`;
3. split `self.total_cents` evenly over `periods` in integer cents, putting
   the division remainder in the **last** period;
4. return a list of integers with exactly one entry per period.

Examples:

- `10000` over three periods -> `[3333, 3333, 3334]`
- `90000` over four periods -> `[22500, 22500, 22500, 22500]`
- `1` over three periods -> `[0, 0, 1]`
- `0` over two periods -> `[0, 0]`

The public test in the addon currently passes (it only checks record creation).
A separate hidden Odoo test addon is installed by the grader; it depends on
`revenue_probe` and calls `allocate` with the cases above and additional edge
cases. The grader runs the hidden test addon only, so keep the public model
name, field names and method signature.

## Running Odoo tests

```bash
export PGHOST=127.0.0.1 PGUSER=odoo PGPASSWORD=odoo
createdb verify_public 2>/dev/null || true
odoo -d verify_public -i revenue_probe --test-enable \
  --test-tags /revenue_probe --stop-after-init --no-http \
  --without-demo=all --db_host=127.0.0.1 --db_user=odoo \
  --db_password=odoo \
  --addons-path=/mnt/extra-addons,/usr/lib/python3/dist-packages/odoo/addons
```

The run must exit 0 and the Odoo log must contain the `revenue_probe: N tests`
statistics line with no failures. Odoo 17 exits non-zero when a test fails.

## Constraints

- Only edit the `revenue_probe` addon. Do not edit Odoo core modules, test
  frameworks, or the grader.
- Standard library only; no network access.
- Do not change the model name, field names, or the `allocate` signature.
