---
name: cpo-eligibility
description: Use to check whether a used car qualifies for factory Certified Pre-Owned and whether the CPO premium is worth it. Triggers include "is this car CPO eligible", "should I pay for CPO", "es un auto certificado".
---

# CPO Eligibility Check

Decide whether a "Certified" vehicle is a factory CPO unit, what that program covers for this VIN,
and whether the price premium is worth paying. Not legal or financial advice.

## Invariants

- Program terms (age and mileage limits, inspection, powertrain and comprehensive terms,
  deductibles, transferability, tiers) change by model year and without notice. Read them from the
  manufacturer's official CPO page at the time of use and record the URL and date. Never quote a
  term from memory or an old capture; if the page cannot be read, say the term is unknown.
- Coverage usually runs from the original in-service date, not the CPO sale date. Confirm it.
- A badge is not a program. Only the manufacturer's certificate for this VIN proves factory CPO.

## Steps

1. Get brand, model year, VIN, odometer, in-service date and the selling dealer.
2. Open the official program page below and record the current eligibility limits and coverage for
   that model year, including tiers.
3. Check the vehicle against those limits and confirm the seller is an authorized brand dealer
   through the manufacturer's dealer locator.
4. Ask the dealer for the factory CPO certificate and the signed inspection report for this VIN.
   Where the brand offers it, confirm warranty registration with the manufacturer by VIN.
5. Value the premium: compare it with a manufacturer-backed extended service contract quote for the
   same term and with self-insuring, using written quotes rather than typical ranges.
6. Report eligibility, coverage with its source and date, the premium decision and open questions.

## Official Program Sources

| Brand | Program Page |
|---|---|
| Acura | https://www.acuracertified.com |
| Ford | https://www.fordbluecertified.com |
| Chevrolet, Buick, GMC | https://www.gmcertified.com |
| Genesis | https://www.genesis.com/us/en/certified |
| Honda | https://automobiles.honda.com/certified |
| Hyundai | https://www.hyundaiusa.com/us/en/certified |
| Kia | https://www.kia.com/us/en/certified-pre-owned |
| Lexus | https://www.lexus.com/lcertified |
| Mazda | https://www.mazdausa.com/certified-pre-owned |
| Ram, Jeep, Chrysler, Dodge, Fiat | https://www.fcacertified.com |
| Subaru | https://www.subaru.com/certified |
| Toyota | https://www.toyotacertified.com |

For another brand, find the program on the manufacturer's own US site; truck, commercial and
luxury notes are in [vertical playbooks](../orchestrator/reference/vertical_playbooks.md).

## Dealer-House Certification Red Flags

- An independent or other-brand dealer sells it as "Certified".
- No factory certificate or inspection report is produced when asked in writing.
- The warranty paperwork names a third-party administrator rather than the manufacturer.
- The stated term or eligibility does not match the official page for that model year.
- A "certification fee" is charged without an inspection report.

## Handoffs

- Vehicle history: [carfax-pdf-review](../carfax-pdf-review/SKILL.md).
- OTD impact of the premium: [otd-calculator](../otd-calculator/SKILL.md).
- Asking the dealer for the certificate: [dealer-reply-drafter](../dealer-reply-drafter/SKILL.md).
- CPO paperwork at signing: [close-day-checklist](../close-day-checklist/SKILL.md).

When installed through directory links, resolve this SKILL.md to its source directory before
following relative file paths.
