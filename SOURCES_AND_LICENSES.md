# Sources, authorship, licenses and traceability

## 1. What this repository is

A **bid-stage real-baseline slice** for a finance middle-platform feature
evolution task. It is not the final order deliverable and not a claim of
platform acceptance. It was built to validate the real Odoo baseline, the
Odoo test framework, the PostgreSQL sidecar, the offline verifier and the
Harbor path before a proposal is submitted.

## 2. Real industrial baseline

- **Project:** Odoo Community 17.0, a real, widely used open-source ERP and
  accounting/finance platform. It is not a fictional system and not a
  Fineract-style reference-only sketch.
- **Image:** `odoo:17.0@sha256:8779f8157ddcc37b84014c94646073f46fd4ad776b7a5d95fc3b0dc73a24a8fa`
- **Version:** `Odoo Server 17.0-20260908`
- **Source commit:** `79f4eb485e656f5e0cfd397b8da70765e77a0fbd`
  (`repos_heads['odoo']` in the image's `odoo/release.py`)
- **License:** LGPL-3.0. The full Odoo source tree is installed in the image
  at `/usr/lib/python3/dist-packages/odoo`. The task keeps the complete
  upstream tree; it does not remove, replace or disable Odoo modules.
- **Attribution files:** `third_party/odoo/LICENSE`,
  `third_party/odoo/COPYRIGHT` and `third_party/odoo/release.py` (the upstream
  version/commit metadata file, showing `79f4eb4…`).
- **Database sidecar:** `postgres:15-alpine@sha256:9b8a3e9df409af98166c2faa940273f65a7a09fe4d5639c12027106aaaf3f8c1`
  (PostgreSQL License; not redistributed in this repository).

The starter addon `revenue_probe`, the hidden addon `revenue_probe_tests`,
the verifier and the documentation were written for this slice. They are
original LGPL-3.0 code/tests. They are not Odoo code and do not claim to be
Odoo-authored.

## 3. Data and provenance

- All test data are synthetic: contract names, integer cents and period lists
  are hand-written fixtures. There is no production data, customer data,
  personal data, credential or secret.
- No third-party source code is vendored in this repository. The Odoo source
  is in the official image, referenced by digest and commit, and remains under
  LGPL-3.0 with its own copyright.
- The final task is planned to add a full revenue-contract addon (amendments,
  approval, billing, revenue catch-up, period-close protection, reports) on the
  same real Odoo baseline. Any new code will be original and licensed
  consistently; any future copied Odoo snippet would remain LGPL-3.0 with
  attribution.

## 4. Licenses and AI training/evaluation

- Our addon, tests, scripts and container files: **LGPL-3.0-or-later**
  (`LICENSE`).
- Documentation and task text: **CC BY 4.0** (`LICENSE-DOCS.md`).
- Synthetic data: **CC0**.
- Upstream Odoo: **LGPL-3.0**, with its own copyright; see
  `third_party/odoo/`.
- Upstream PostgreSQL image: PostgreSQL License; see
  `THIRD_PARTY_NOTICES.md`.

LGPL-3.0 and CC BY 4.0 permit use, reproduction, modification, redistribution
and use for training and evaluating AI models, subject to their attribution and
source-availability terms. We do not grant rights that the upstream licenses do
not grant.

## 5. Authorship

The slice was authored for this order with AI assistance; the responsible
project lead is `laisy25`. The source path used here is the **real open-source
project** path (Odoo 17.0 Community), not a claim of a real customer
engagement, a human senior-engineer title, or Odoo team endorsement.

## 6. What was actually run

On 2026-12-27 (Asia/Shanghai), Harbor 0.31.0 with the pinned Odoo 17.0 image
and a PostgreSQL 15 sidecar:

- `harbor run -p . -a oracle` → reward 1.0; hidden `revenue_probe_tests`
  suite: 0 failed, 0 error(s) of 7 tests; the public addon test passes.
- `harbor run -p . -a nop` → reward 0.0; the same 7 hidden tests fail with
  `NotImplementedError`.
- The verifier sees only `lo` in `/sys/class/net`; there is no external
  network.
- Odoo's own test runner exits non-zero on test failures; the verifier also
  checks the exact `0 failed, 0 error(s) of 7 tests` line.

## 7. What is not in this slice

The full revenue-contract domain is **not** implemented here: amendments,
approval workflow, multi-performance-obligation SSP reallocation, cumulative
catch-up, billing/invoice/credit-note generation, period-close protection,
deferred-revenue reports, 25-30 hidden acceptance tests, 15+ mutants, model
trial, anti-cheat audit, milestone/dependency/checkpoint/timestamp/token
records. Those are planned for the final delivery.
