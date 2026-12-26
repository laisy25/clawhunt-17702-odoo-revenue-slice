# Odoo real-baseline slice: scope and final plan

## Purpose

This slice is the pre-bid validation of the **real Odoo 17.0 Community**
baseline for a finance middle-platform feature-evolution task. It proves that
we can run the real Odoo source tree, the real ORM, the real test framework
and a PostgreSQL sidecar in an offline Harbor environment, with a hidden Odoo
addon as the grader.

It is a **vertical slice**, not the final task.

## In this slice

- Real Odoo 17.0 Community image, pinned by digest; full source in the image.
- PostgreSQL 15 sidecar sharing a network namespace with the main container;
  no external network.
- Starter addon `revenue_probe`: one model and one unimplemented method.
- Hidden addon `revenue_probe_tests`: 7 Odoo `TransactionCase` tests.
- Harbor 1.4 task, shared verifier, oracle/nop, network-isolation check.
- Oracle 1.0; nop 0.0; hidden tests fail on the starter with
  `NotImplementedError`; public starter test passes.

## Not in this slice (final delivery)

- Revenue contract, performance obligations, SSP allocation, monthly schedule.
- Contract amendments: price/term/scope, separate-contract test, cumulative
  catch-up, closed-period protection.
- Approval workflow with requester/approver separation and thresholds.
- Billing schedule, customer invoice, credit note, tax, idempotent invoice run.
- Journal entries through Odoo `account.move`, account balances and lock dates.
- Deferred-revenue roll-forward, amendment impact and reconciliation reports.
- 25-30 hidden Odoo acceptance tests, 15+ semantic mutants, model trial,
  anti-cheat audit, milestone/dependency/checkpoint/timestamp/token records.
- Final repository and fixed tag/commit.

## Relation to the final task

The final task is planned to keep the exact real Odoo baseline and the same
hidden-addon/verifier pattern, and to add a full original Odoo addon
`revenue_contract` on top of the unmodified upstream source. The solver would
evolve that addon across the contract, approval, billing, revenue, ledger,
close and report modules while the hidden Odoo test addon grades it.
