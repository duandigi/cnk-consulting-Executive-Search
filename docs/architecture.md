# Architecture

Project: cnk-consulting-Executive Search

Team: Team CNK Consulting Việt Nam

Built by: Duẩn Digi

Source website: https://cnk-consulting.com.vn/

## Layers

1. Source layer: official statistics, public job boards, company career pages, salary surveys, competitor websites, CNK website, consultant input.
2. Adapter layer: one documented adapter design per source, with terms, rate limit, fields, health check, and failure isolation.
3. Raw layer: original public evidence with URL, collection time, and parse status. Private raw data never enters the public repository.
4. Clean layer: CNK schema, dedupe, taxonomy mapping, salary parsing, missing-field audit.
5. Analysis layer: demand, salary, scarcity, talent map, competitor, FDI, feasibility.
6. QA layer: independent evidence, calculation, taxonomy, brand, and confidentiality review.
7. Delivery layer: client brief, internal note, public report, authority content, dashboard input.

## Master and modules

The master skill `cnk_consulting_executive_search` routes work to 12 specialist modules under `skills/modules/` and enforces quality gates.
