---
name: state-fee-lookup
description: Look up reviewed tax rates, doc-fee limits, title fees, registration rules and trade credit for US states and DC, with explicit unknown fields and source verification. Triggers include "what's the doc fee in X", "NJ sales tax rate", "Texas DMV fees", "州的税率", "doc fee cap", "trade-in credit", and "cual es la tasa de impuesto del estado".
---

# State Fee Lookup

The public dataset covers 50 states and DC as a research index. Coverage does not mean all fields are verified or every tax mechanism is implemented. Do not answer from a legacy numeric value whose `field_provenance.status` is `unverified`.

## Lookup procedure

1. Resolve the vehicle's registration state and applicable transaction jurisdiction. Identify purchase versus lease, dealer versus private seller, vehicle/powertrain class, date, trade eligibility, exemptions and rebates.
2. Read the exact field in `../orchestrator/scripts/state_fees.json` together with its provenance. For a reviewed field, verify that the saved value matches the cited source value, the source is official, the review date is not stale/future, and the transaction is within the recorded effective scope.
3. If the field is unverified, follow the official agency/statute link and verify that field. Record the actual date of review, the applicable effective period if known, and the narrow transaction scope. Never copy an old record's verification date into a new review.
4. For doc fees, distinguish a maximum from a disclosure rule, a finance-contract safe harbor, a filing fee or a typical dealer charge. Null plus unverified provenance means unknown. It does not mean unlimited.
5. For registration, quote the actual class/weight/term/locality/plate/powertrain formula or obtain the transaction-specific fee. The calculator requires explicit title and registration values.
6. Use the state calculator only when its profile supports the transaction and all required field evidence passes. Otherwise request an itemized dealer/DMV calculation.

`check_freshness.py` is a gate by default. `--report-only` allows a report containing unverified fields; malformed and empty data still fail. `--calculator` checks the enabled profiles' required tax fields. `--state XX` narrows the report. A passing profile check does not verify all other fields in that state.

## Reviewed field table

The reviewed-field table is generated from the JSON in [state fees](../orchestrator/reference/state_fees.md#reviewed-field-summary). Reviewed dates and applicability live with each field in JSON. Unverified legacy rates and fees are deliberately not printed there.

## Source and calculation boundaries

Per-state scope limits that change a calculation (MD, TX, VA, NC, IL, MI, NJ, NY, CT) are stated once in [OTD calculator](../otd-calculator/SKILL.md#state-differences-that-must-survive-the-calculation). Treat them as calculation inputs, not optional footnotes.

Virginia, New Jersey and North Carolina have no verified doc cap; never quote one. Cited rules require disclosure or itemization, but the review does not claim to have proved the absence of every potentially applicable limit. These fields remain unverified until that question is resolved.

[State reference and official sources](../orchestrator/reference/state_fees.md) · [OTD calculator](../otd-calculator/SKILL.md).

When installed through directory links, resolve this SKILL.md to its source directory before following relative file paths. Those paths refer to the repository layout.
