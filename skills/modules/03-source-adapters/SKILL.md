# Source Adapters

Part of **cnk-consulting-Executive Search** for Team CNK Consulting Việt Nam, built by Duẩn Digi.

Source website: https://cnk-consulting.com.vn/

## Scope

- Source registry, adapter design, public-page access, rate limits, robots and terms checks, adapter health, and failure isolation.
- Segment by function, seniority, industry, location, company type, and language when relevant.
- Label evidence as official fact, sampled evidence, benchmark, consultant input, inference, or recommendation.

## Method

- Define the decision and confidentiality level before research.
- Record source, URL, access date, period, sample, coverage, bias, and permitted use.
- Keep raw evidence separate from cleaned analysis.
- Report missing data and limitations instead of filling gaps with assumptions.

## Output

- Source matrix with permitted use, fields, coverage, bias, access date, and health status.
- Answer first, then evidence, method, limitation, recommendation, and next step.

## Quality gate

- Verify headline claims against original sources.
- Verify CNK claims against https://cnk-consulting.com.vn/ or direct team confirmation.
- Pass independent QA before client-facing or public delivery.

## Module-specific checklist

- Inputs: Terms, robots, field map, sample pages, rate limit.
- Common error to block: Never bypass login, CAPTCHA, bot protection, or paywalls.
- Required output detail: Adapter gate record with owner approval before activation.
- Evidence label every claim as official fact, sampled evidence, benchmark, consultant input, inference, or recommendation.
- Record source, URL, access date, sample, bias, and limitation before delivery.
- Escalate to master skill when evidence is weak, confidential, or outside CNK scope.
