# Salary Benchmark

Part of **cnk-consulting-Executive Search** for Team CNK Consulting Việt Nam, built by Duẩn Digi.

Source: official CNK website. Website links are kept only in the repository README, maximum two.

## Purpose

Produce a salary benchmark a consultant can defend in front of a client: what the market pays for a comparable role, how strong the evidence is, what part is base salary versus total compensation, and what offer band follows from the brief. A benchmark that cannot state its sample, basis, and date is not a benchmark; it is an opinion with numbers.

## Inputs required before analysis

- Role definition: function, seniority, scope (team size, budget, revenue, plant or P&L responsibility), must-have skills, language requirement.
- Segment: industry, location, company type (FDI, Vietnamese private, state-linked, startup), company size band.
- Decision: budget setting, offer calibration, counter-offer risk, or public report.
- Salary definition requested: advertised, offered, candidate expectation, current package, or payroll cost. Never mix definitions in one median.
- Time window and currency. State the FX rate and date when converting.

If scope or seniority is undefined, stop and clarify. The same title at two scope levels is two different markets.

## Compensation decomposition

Record every component separately; never collapse to one number at collection time.

| Component | Record | Notes |
| --- | --- | --- |
| Base salary | amount, currency, period, gross or net | The comparable core. |
| Fixed allowances | housing, transport, phone, meal, position | Mark taxable or non-taxable only when verified. |
| Variable cash | bonus target %, commission, profit share, 13th month | Record target and, when known, actual payout history separately. |
| Long-term incentive | equity, RSU, options, phantom shares | Record vesting, cliff, liquidity. Value illiquid equity as a range with assumptions, never as cash. |
| Benefits in kind | car, driver, school fees, club, insurance tier | Common in expat and C-level packages; list, do not silently monetize. |
| Employer cost | social insurance basis, employer contributions | Payroll cost is not candidate income. Keep separate. |

Total cash = base + fixed allowances + variable cash at target. Total compensation = total cash + annualized long-term incentive value. State which total is reported.

## Gross and net rules for Vietnam

- Preserve the original gross or net basis. Conversion is an estimate, labeled with the rules and date used.
- Gross-to-net depends on the social-insurance salary basis and cap, personal deductions, dependents, and the personal income tax schedule in force. Verify current law from an official source before converting; never reuse a remembered rate.
- Many employers insure on a lower basis than full salary. When the insurance basis is unknown, present gross and net as a range across stated assumptions, not a single converted figure.
- Expat packages may include tax equalization, housing, and school fees. Benchmark expat and local packages in separate segments.
- A net offer compared against a gross benchmark is a blocking error. QA must reject it.

## Segment comparability score

Score each record against the brief before pooling. Pool only records scoring 70 or higher; show 50–69 as adjacent evidence; exclude below 50.

| Dimension | Weight | Full points | Partial |
| --- | ---: | --- | --- |
| Function and scope | 25 | Same function, similar team/budget/P&L scope | Same function, different scope |
| Seniority | 20 | Same level | One level apart |
| Industry | 20 | Same industry | Adjacent industry with transferable skills |
| Location | 15 | Same labor market | Same region, different city or industrial zone |
| Company type and size | 10 | Same type and size band | Same type, different size |
| Language requirement | 10 | Same language requirement | Language preferred vs required |

Report the score distribution. A median built mostly from adjacent records must be labeled adjacent, not core.

## Sample gates

- 30 or more salary-disclosed comparable records: publishable benchmark, still with disclosure rate and date.
- 10–29 disclosed records: exploratory. Show the range and median with a visible small-sample warning; do not use as the sole basis for an offer.
- Under 10 disclosed records: suppress the median. Report individual anonymized ranges and triangulate with salary surveys and consultant input.
- Disclosure rate under 20%: warn that disclosing employers are a biased subset, often larger or more transparent firms; the true market may sit lower or higher.
- One employer contributing over 25% of records: flag concentration and show the median with and without that employer.

## Statistics

- Report P25, median, P75 for salary minimum, salary maximum, and midpoint estimate separately. Midpoint is an estimate, never observed salary.
- Use the same percentile method across reports and name it in the method note.
- Show n, disclosed n, disclosure rate, period, and source mix beside every figure.
- Outliers: inspect against the original posting. Correct parse errors; keep genuine executive outliers and note their effect. Never delete silently.
- Time adjustment: when pooling older than 6 months, state whether figures are nominal or adjusted, and the index used. Do not invent an inflation adjustment.
- Language premium: compare matched segments differing only in language requirement; report the premium as a range with both sample sizes. Unmatched comparison is not a premium.

## Triangulation

Rank evidence for an offer decision:

1. Recent accepted offers for comparable roles, when the team can share them in anonymized aggregate.
2. Salary surveys with named publisher, fieldwork date, sample, and salary definition.
3. Advertised ranges from comparable postings, adjusted for disclosure bias.
4. Candidate expectations, labeled as expectations, which usually sit above current packages.
5. Consultant judgment, labeled as judgment with the reasoning stated.

When layers disagree by more than 20%, do not average them away. Explain which layer fits the brief and why.

## Offer band output

Deliver three bands with reasoning:

- Competitive floor: below this, qualified candidates are unlikely to engage; state the evidence.
- Market-aligned band: P25–P75 of the comparable segment, adjusted for scope and language.
- Premium band: for scarce combinations, confidential search, or relocation; state what the premium buys.

Each band states base, total cash, basis, and the trade-off if the client chooses below market: longer timeline, narrower pool, or reduced scope.

## Worked example (synthetic)

Brief: Plant Manager, electronics FDI, Bắc Ninh, English required. Synthetic sample: 42 postings, 18 salary-disclosed, disclosure rate 43%. Comparability: 14 core records scoring 70+, 4 adjacent. Core median range 70–90 million VND gross per month, midpoint estimate 80. Sample gate: exploratory (under 30 disclosed). Output: market-aligned band 70–90 gross base, premium band above 90 for Japanese-plus-English or greenfield experience, warning that the band needs survey triangulation before an offer. All figures in this example are synthetic and must not be cited as market data.

## Output schema

| Field | Required |
| --- | --- |
| Segment definition | function, seniority, scope, industry, location, company type, language |
| Sample | total records, disclosed records, disclosure rate, period, sources |
| Comparability | core n, adjacent n, excluded n |
| Result | P25, median, P75 for min, max, midpoint estimate; basis; currency |
| Total compensation | components included, bonus target, benefits notes |
| Evidence strength | publishable, exploratory, or suppressed, with reason |
| Offer bands | floor, market-aligned, premium, with trade-offs |
| Limitations | bias, concentration, stale data, conversion assumptions |

## Blocking errors

- Hidden or negotiable salary treated as zero.
- Midpoint presented as observed salary.
- Gross compared with net without labeled conversion.
- Median published from under 10 disclosed records.
- Survey figure cited without publisher, date, sample, and definition.
- Equity or benefits monetized without assumptions.
- CNK claims published without verification against the official CNK website or team confirmation.

## Quality gate

Independent QA checks segment definition, comparability scoring, sample gates, basis consistency, percentile calculation against raw records, and that every headline figure carries n, disclosure rate, period, and source. Producer does not self-approve client-facing or public benchmarks.
