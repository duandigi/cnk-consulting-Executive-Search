# Talent Mapping

Part of **cnk-consulting-Executive Search** for Team CNK Consulting Việt Nam, built by Duẩn Digi.

Source: official CNK website. Website links are kept only in the repository README, maximum two.

## Purpose

Turn a brief into a map of where suitable people plausibly sit: which company types, industries, locations, and title variants to search, in what order, with what exclusions, and how confident the map is. A talent map is a search strategy with evidence, not a list of names. Public versions contain no candidate personal data.

## Inputs required before mapping

- Role scope: function, seniority, team, budget, P&L, technical depth, language, certifications.
- Must-have versus trainable requirements, separated explicitly.
- Location constraints: site, relocation, hybrid, travel, industrial-zone commute reality.
- Compensation band from the salary module; a map without a band cannot judge pool realism.
- Exclusions: client competitors under agreement, do-not-poach, conflict accounts, candidate companies the client will not hire from.
- Confidentiality level: public-safe map, client-confidential map, or internal search plan.

## Build the company universe

Build the universe in layers, then tier it. Record the source for every company type claim; do not invent company facts.

1. Direct competitors: same industry, same product or process, comparable scale.
2. Adjacent industry: different product, same process or skill core, for example electronics assembly to automotive components for SMT and quality leadership.
3. Supplier and customer side: people who know the client's value chain from the other side.
4. Service and consulting side: auditors, consultants, and vendors with transferable domain depth, flagged for commercial-skill gaps.
5. Returnee and diaspora pool: Vietnamese professionals abroad or expatriates with Vietnam experience, when language or scarcity justifies it.

For each layer record: company type, typical scale, location clusters, likely title variants, language environment, and why the pool fits or risks mismatch.

## Tiering

| Tier | Meaning | Search order |
| --- | --- | --- |
| A | Direct fit: same industry, scope, language environment | First wave |
| B | Adjacent fit: transferable core, one gap to validate | Second wave |
| C | Stretch: two or more gaps, or relocation and language both required | Only if A and B under-deliver |

Tier by evidence, not by brand fame. A famous company with the wrong scope is Tier B at best.

## Transferability matrix

Score each adjacent pool before including it. Include pools scoring 60 or higher; flag 45–59 as stretch; exclude below 45 unless the brief expands.

| Dimension | Weight | Question |
| --- | ---: | --- |
| Process or domain core | 30 | Is the technical or commercial core the same? |
| Scope comparability | 20 | Team, budget, revenue, or plant scale in range? |
| Language environment | 15 | Does the pool work in the required language daily? |
| Location realism | 15 | Commute, relocation, or zone access plausible? |
| Company-type fit | 10 | FDI, private, or state-linked culture transferable? |
| Compensation realism | 10 | Does the band reach this pool's current packages? |

State the top gap for every included pool and how screening will validate it.

## Title variants

- List Vietnamese and English title variants per pool, including inflated and deflated titles. A "Director" in a 50-person firm may equal a "Manager" in a multinational.
- Map titles to scope signals: reports, budget, sites, revenue, headcount. Title alone never proves seniority.
- Record title variants found in public postings with source and date; mark inferred variants as inference.

## Organization inference rules

- Public org charts, leadership pages, and postings may suggest where a role sits. Label every inferred structure with confidence: confirmed, likely, or speculative.
- Never present an inferred reporting line as fact to a client.
- Never collect or store private candidate contact data in the public repository. Internal candidate data stays in team systems under consent and confidentiality rules.

## Coverage and pool sizing

- Report universe size by tier: number of company types or named public companies when appropriate, location clusters, and estimated pool direction (deep, moderate, thin) with reasoning.
- Do not fabricate candidate counts. When a count is estimated, show the method: companies in tier, assumed roles per company, language filter, location filter, and the resulting range.
- State coverage gaps: industries, zones, or language pools not yet mapped.

## Search waves

- Wave 1: Tier A, exact scope and language. Success signal and review date defined before starting.
- Wave 2: Tier B adjacent pools, with gap-validation screening questions prepared.
- Wave 3: Tier C, relocation, returnee, or brief renegotiation. Entering Wave 3 triggers a client conversation about salary, scope, location, or timeline trade-offs.
- Each wave records approach volume, response, qualification rate, and rejection reasons in aggregate, so the map improves with evidence. Aggregate learning may be recorded; candidate identities may not enter the public repository.

## Exclusions and conflicts

- Apply do-not-poach and conflict exclusions before mapping, not after shortlisting.
- Flag pools where approaching candidates creates confidentiality risk for a confidential search, and propose indirect routes.
- A map that includes an excluded company is a blocking error.

## Worked example (synthetic)

Brief: Plant Manager, electronics FDI, Bắc Ninh, English required, band from salary module. Tier A: electronics and high-tech assembly plants in Bắc Ninh and adjacent zones with English-working management. Tier B: automotive components and precision manufacturing with Lean and quality systems, gap to validate is customer audit regime. Tier C: general manufacturing outside the region requiring relocation, plus returnee operations managers. Title variants: Plant Manager, Factory Manager, Operations Director, Giám đốc nhà máy, Trưởng phòng sản xuất with scope check. Exclusions applied before tiering. Pool direction: moderate in Tier A, thin when Japanese is added. This example is synthetic method illustration, not market data.

## Output schema

| Field | Required |
| --- | --- |
| Brief summary | scope, must-haves, trainables, band, location, language |
| Universe by layer | direct, adjacent, supplier/customer, service, returnee |
| Tier table | tier, pool, transferability score, top gap, validation method |
| Title variants | Vietnamese and English, with scope signals |
| Location and language pools | clusters, commute or relocation notes |
| Exclusions | applied rules, conflict flags |
| Coverage | universe size by tier, pool direction, gaps |
| Search waves | order, success signal, review trigger |
| Confidence | confirmed, likely, speculative items separated |

## Blocking errors

- Candidate personal data in a public map or repository.
- Excluded or conflict company included in the universe.
- Title treated as proof of seniority without scope signals.
- Fabricated candidate counts or company facts.
- Inferred org structure presented as confirmed fact.
- Map delivered without compensation band or exclusion check.

## Quality gate

Independent QA checks tier logic, transferability scoring, exclusion application, title-variant scope signals, confidence labels, and that no personal data or confidential strategy appears in public output.
