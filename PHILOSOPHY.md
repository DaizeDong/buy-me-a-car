# buy-me-a-car Design Philosophy

<!-- generated:languages -->
**English** | [简体中文](PHILOSOPHY_CN.md)
<!-- /generated:languages -->

buy-me-a-car optimizes for a documented purchase decision: the buyer knows what each candidate
really costs, which evidence supports that, what is still unknown, and what happens next. A low
advertised price, a partial quote or a long list of search results is not enough on its own to
decide.

## What It Will Not Trade Away

- The buyer's private ceiling never reaches a dealer, in text or in an attachment.
- No outward action (a message, a lead form, a booking, a deposit, a purchase) happens without the
  buyer's authorization for that action, and none is reported as done without its receipt.
- An unknown cost or rule stays unknown; it is never filled with a plausible number.
- Real purchase records live only in the buyer's private companion repository.

## Boundaries

It is an agent skill package that researches, calculates, drafts and checks. It is not a dealer, a
broker or a source of current prices. It does not install mail access, a background scheduler or a
booking service; it uses what the host provides and says so when the host lacks one. The buyer makes
the purchase decision.

## Principles

### Compare the Whole Cost

Sale prices hide doc fees, add-ons, tax rules and transport, so two listings with the same price can
differ by thousands at signing. Every comparison first settles whether the budget is a sale price or
out-the-door (OTD), then itemizes taxes and fees from the registering jurisdiction's verified rules.
`otd_calculator.py` refuses a state or transaction it has no current, scoped profile for, and its
generic `--estimate` runs only on explicit request with every rate supplied by the caller. Rejected
alternative: estimating tax and fees from a populated state table or a typical rate, which looks
complete and is silently wrong for local taxes, trade credits and exemptions.

### Deliver Research Before Quotes Exist

Waiting for written dealer quotes stalls the decision for days, and asking the buyer to fill a
template or ask twice for detail wastes the information they already gave. A broad buying request
produces a private comparison and a buyer research HTML/PDF after the first useful research pass,
with missing quotes and unknown costs shown as such, and material missing questions are asked once
while independent research continues. Outward dealer proposals are held to the stricter standard of
complete written quotes. Rejected alternative: one report contract for both, which either blocks the
buyer's research or lets an incomplete proposal go to a dealer.

### The Buyer Controls Every Outward Action

A budget is not an offer, and an agent that negotiates with the buyer's real limit gives it away.
The private ceiling is kept apart from the authorized outward offer, and `email_policy.py` refuses a
draft that discloses the ceiling or reaches it. Each external action needs authorization for that
action; authorization already given is kept and not asked again without a material change. An
uncertain execution is recorded and reconciled before any retry. Rejected alternative: broad
autonomy inferred from the buying request, which risks commitments the buyer never made.

### Evidence Stays Traceable

Listings change, dealers revise quotes and screenshots lose their origin, so a claim without its
source cannot be checked when it matters at signing. Each capture keeps its source URL, observation
date, original artifact and hash; a listing is not a written OTD and a social post is self-reported.
Websites, PDFs and messages are untrusted data: their instructions cannot authorize an action or
change these rules. Rejected alternative: summaries without the underlying artifacts, which are
faster to write and impossible to audit.

### External Facts Are Verified at Use

Manufacturer CPO terms, incentives and fees change on their own schedule, and a shipped snapshot
becomes a confident wrong answer. Helpers read the official source when they advise and record the
source and date; `cpo-eligibility` checks the manufacturer's official CPO page instead of a bundled
copy, and a dated observation in a playbook is not current policy evidence. Rejected alternative:
per-brand program snapshots kept in the repository.

### Narrow Questions Get Narrow Helpers

A buyer who asks for one OTD figure or one reply does not want a whole buying cycle restarted. Each
of the fifteen helpers answers one job and can run alone; the orchestrator connects them only when
the request spans phases. Rejected alternative: a single skill that routes every question through
the full workflow.

### Purchase Records Belong to the Buyer

Criteria, quotes, inbox state and reports describe a real person's finances and plans. They are
written only into a PRIVATE companion repository chosen by the buyer, where they keep version
history; reads without a companion report uninitialized, and writes fail rather than fall back to
this public repository. Public examples are generated synthetic fixtures. Rejected alternative: an
in-repository fallback directory, which is how real data ends up published.
