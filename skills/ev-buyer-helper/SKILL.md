---
name: ev-buyer-helper
description: Use when buying an EV or plug-in hybrid. Triggers include "EV incentives", "is the $7,500 credit still available", "NACS adapter", "home charging", "EV battery health", "买电车", "电车补贴", "comprar un carro electrico".
---

# EV Buyer Helper

The EV layer on top of the normal OTD and negotiation flow: incentives, charging, range and
used-battery diligence. Not tax, legal or financial advice.

## Invariants

- Federal clean-vehicle credits (IRC 30D new, 25E used, 45W lease pass-through) ended for vehicles
  acquired after 2025-09-30 (Public Law 119-21). Never put them in current OTD or net-price math.
  A vehicle under a binding contract with a payment on or before that date is the only exception.
  Source: the [IRS OBBB FAQ](https://www.irs.gov/newsroom/faqs-for-modification-of-sections-25c-25d-25e-30c-30d-45l-45w-and-179d-under-public-law-119-21-139-stat-72-july-4-2025-commonly-known-as-the-one-big-beautiful-bill-obbb).
- State and utility rebates, manufacturer incentives, charging networks and battery warranties
  change without notice. Verify each one at the time of use on the program's official page and
  record the date; if it cannot be verified, say it is unknown instead of quoting a remembered
  amount.
- Gross OTD comes from [otd-calculator](../otd-calculator/SKILL.md); incentives are listed
  separately and only once confirmed.

## Steps

1. Confirm BEV or PHEV, new or used, registration state, home charging access and daily range need.
2. Check current incentives: state energy office or DMV rebate page, utility programs, the
   manufacturer's offer page. Record source and date per item.
3. Charging: connector (NACS or CCS1) and adapter needs, home Level 2 install feasibility.
4. Used EV: obtain a battery State-of-Health report and the remaining high-voltage battery warranty
   before deposit; a CPO claim goes through [cpo-eligibility](../cpo-eligibility/SKILL.md).
5. Watch for EV-only dealer fees (prep, conditioning, cable) and in-transit stalls.

For the full method (charging, range sizing, SoH thresholds, depreciation, dealer tactics, walk
conditions and the historical credit mechanics), read
[EV buyer playbook](../orchestrator/reference/ev_buyer_playbook.md). For leases read
[lease playbook](../orchestrator/reference/lease_playbook.md).

When installed through directory links, resolve this SKILL.md to its source directory before
following relative file paths.
