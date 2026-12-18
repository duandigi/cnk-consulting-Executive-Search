# Industry, Market and Macro Forecast

Part of **cnk-consulting-Executive Search** for Team CNK Consulting Việt Nam, built by Duẩn Digi.

Source: official CNK website. Website links are kept only in the repository README, maximum two.

## Purpose

Analyze an industry or occupation under domestic and global forces, then forecast hiring, salary, and scarcity with scenarios that can be checked later. Forecast means a dated, falsifiable statement with assumptions, probability language, leading indicators, and a review date. A forecast without a review date is commentary.

## Force framework: PESTLE plus health

Analyze seven force groups. For each force record current state, direction, transmission channel to the industry, affected occupations, time lag, and evidence.

| Force | Domestic signals | Global signals | Transmission to hiring |
| --- | --- | --- | --- |
| Political and policy | Industrial policy, public investment, tax, labor law, minimum wage, administrative reform | Trade policy, tariffs, sanctions, export controls, supply-chain relocation | Plant location, compliance roles, project hiring, cost pressure |
| Economic | GDP, PMI, credit, interest rates, inflation, consumption, real estate cycle | Global demand, commodity and energy prices, exchange rates, shipping costs | Order volume, expansion or freeze, salary budgets |
| Social | Demographics, urbanization, education supply, migration, work preferences | Remote work norms, diaspora movement, skill migration | Labor supply, location pools, retention |
| Technology | Automation adoption, AI in workflow, digital infrastructure | AI capability, semiconductor cycle, platform shifts | Task substitution, new roles, skill premium |
| Legal and regulatory | Licensing, sector regulation, data and environment rules | ESG, carbon border, product standards, audit regimes | Compliance, quality, EHS, legal demand |
| Environment and climate | Flood, heat, drought, energy supply, industrial-zone resilience | Climate events, energy transition, critical minerals | Site risk, insurance, green roles, relocation |
| Health | Disease outbreaks, occupational health, healthcare capacity, aging care demand | Pandemics, medical supply chains, health tourism | Absenteeism, care occupations, pharma and hospital hiring |

Never list forces generically. Each force must name the channel: force, then industry mechanism, then occupation effect, then hiring or salary effect, with lag.

## Industry analysis structure

1. Industry definition and value chain: upstream, core, downstream, substitutes, regulators.
2. Demand drivers and their indicators, domestic and export separated.
3. Supply constraints: capital, land, energy, materials, skilled labor, licenses.
4. Competition structure: concentration, FDI share, state share, SME fragmentation, barriers.
5. Labor profile: occupations, seniority mix, language, location clusters, training pipeline.
6. Difficulty: current constraints ranked by evidence, not by headline volume.
7. Potential: growth headroom, upgrading path, adjacent markets, policy support, with conditions.
8. Sensitivity matrix: which force moves this industry most, scored in taxonomy/industry-sensitivity.csv as starting hypothesis, revised with evidence.

## Difficulty and potential scoring

Score each 0-5 with evidence; report separately, never net into one number.

Difficulty signals: input cost pressure, demand volatility, regulatory burden, skilled-labor shortage, capital access, climate or health exposure.
Potential signals: demand growth headroom, policy support, FDI or export momentum, technology upgrading, labor pipeline depth, adjacent-market optionality.

High difficulty plus high potential means selective opportunity with premium skills. Low difficulty plus low potential means stable but stagnant. State the quadrant and what would move it.

## Forecast method

1. Define the forecast object precisely: hiring demand, salary band, scarcity score, or occupation growth, for a named segment and horizon, 3, 6, 12, or 36 months.
2. Baseline from repeated snapshots or official series. No baseline, no forecast; deliver a monitoring plan instead.
3. Leading indicators: PMI new orders, FDI implemented capital, project approvals, job-posting snapshots, salary disclosure movement, graduate supply, policy effective dates.
4. Three scenarios: base, upside, downside. Each scenario states assumptions, indicator path, probability range, and hiring or salary implication.
5. Sensitivity: name the two assumptions that move the result most.
6. Register the forecast in templates/forecast-registry.md with review date and scoring rule before publishing.
7. At review, score direction, magnitude, and timing separately. Update indicator weights from outcomes, not from narrative.

## Probability language

Use calibrated words with ranges: very likely 80-95%, likely 60-80%, even chance 40-60%, unlikely 20-40%, very unlikely 5-20%. Never state certainty about policy, markets, or health events. Distinguish forecast from target, plan, and hope.

## Domestic and global separation

Analyze global force, then Vietnam transmission, then local segment effect. Global growth does not automatically mean Vietnam hiring growth; check export share, FDI parent decisions, tariff exposure, and domestic demand offset. State where the chain can break.

## Health and social shock handling

For epidemics, heat, floods, or care-demand shifts: estimate affected occupations, absenteeism and location effects, temporary versus structural demand, and recovery lag. Do not forecast disease spread; use official health authority scenarios as inputs and label them.

## Output schema

| Field | Required |
| --- | --- |
| Industry and segment | definition, value chain, locations |
| Force table | seven forces, state, direction, channel, lag, evidence |
| Difficulty score | signals, evidence, quadrant |
| Potential score | signals, evidence, conditions |
| Forecast | object, horizon, baseline, three scenarios, probabilities |
| Leading indicators | indicator, source, frequency, trigger level |
| Sensitivity | two assumptions that move result most |
| Registry entry | forecast ID, review date, scoring rule |
| Limitations | data gaps, break points in transmission chain |

## Blocking errors

- Forecast without baseline, horizon, assumptions, or review date.
- PESTLE list without transmission channel to occupations.
- Global trend copied to Vietnam without transmission check.
- Difficulty and potential netted into one score.
- Certainty language about policy, market, or health outcomes.
- Registered FDI capital read as jobs; one quarter read as trend.

## Quality gate

Independent QA checks force evidence, channel logic, baseline data, scenario arithmetic, probability language, registry entry, and that difficulty and potential remain separate.
