# Repeated snapshot design

Demand and salary change claims require identical snapshot design.

- Fixed query set per segment: keywords, filters, location, experience band, source list. Changes create a new series, labeled as break.
- Fixed cadence: monthly for demand, quarterly for salary. Record collection date and source health per run.
- Same dedupe rules and taxonomy version per series; taxonomy upgrades re-map historical raw data or mark series break.
- Report level and change separately: unique postings, unique employers, repost rate, disclosure rate, median salary range.
- Seasonality: compare year-on-year for hiring cycles, especially post-Tet and graduation seasons.
- Raw snapshots stay out of the public repository when they contain personal data; publish aggregates with method.
