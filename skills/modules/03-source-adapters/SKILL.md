# Source Adapters

Part of **cnk-consulting-Executive Search** for Team CNK Consulting Việt Nam, built by Duẩn Digi.

Source: official CNK website. Website links are kept only in the repository README, maximum two.

## Purpose
Design lawful, low-volume, reproducible collection per source. No adapter activates without a recorded gate review.

## Adapter gate checklist
Terms review, robots review, permitted fields, rate limit, user-agent honesty, failure handling, parse accuracy on a hand-checked sample of at least 30 postings, owner approval, review date.

## Hard rules
- Public pages only. No bypassing CAPTCHA, bot protection, login walls, or paywalls.
- No private candidate or recruiter personal data. Company-level public facts only.
- Low volume, cache by query, stop on rate-limit or block signals; never rotate identity to evade limits.
- Raw layer preserves original text and URL; clean layer is derived and reproducible.

## Health monitoring
Per adapter: last successful run, parse failure rate, field completeness, schema change detection, block events. A silent adapter producing stale data is worse than a stopped adapter; label stale data with collection date in every output.

## Output
Adapter design record per source in the source registry: status, fields, limits, accuracy, owner, next review.

## Blocking errors
- Collecting before gate review; evading blocks; storing personal data; publishing stale snapshot as current demand.
