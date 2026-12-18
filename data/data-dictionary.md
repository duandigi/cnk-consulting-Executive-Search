# Data dictionary

Project: cnk-consulting-Executive Search. Team: Team CNK Consulting Việt Nam. Built by: Duẩn Digi. Source website: https://cnk-consulting.com.vn/

| Field | Type | Required | Rule |
| --- | --- | --- | --- |
| source | string | yes | Source registry name |
| source_url | URL | yes | Public http/https URL, unique in clean data |
| collected_at | date | yes | ISO date YYYY-MM-DD |
| posted_at | date | no | ISO date when visible |
| deadline | date | no | ISO date when visible |
| title_raw | string | yes | Original job title |
| function | taxonomy | yes | Map to taxonomy/functions.csv |
| seniority | taxonomy | yes | Map to taxonomy/seniority.csv |
| industry | taxonomy | yes | Map to taxonomy/industries.csv |
| company_type | taxonomy | yes | Map to taxonomy/company-types.csv |
| location | taxonomy | yes | Map to taxonomy/locations.csv location_vi |
| salary_raw | string | yes | Original salary text, including Negotiable |
| salary_min | number | conditional | Required only when salary_disclosed=true |
| salary_max | number | conditional | Required only when salary_disclosed=true, min <= max |
| salary_currency | string | conditional | Example VND million, USD |
| salary_period | enum | conditional | month, year |
| salary_basis | enum | conditional | gross, net, unknown |
| salary_disclosed | boolean | yes | true/false only |
| experience_raw | string | no | Original experience text |
| skills | string | no | Semicolon-separated normalized skills |
| dedupe_key | string | yes | Unique clean-record key |
| parse_status | enum | yes | verified, partial, failed |
| evidence_strength | enum | no | strong, moderate, weak |
| notes | string | no | Method note, never confidential candidate data |

Hidden, negotiable, competitive, and login-to-view salary is missing data. It must have salary_disclosed=false and empty salary_min/salary_max.
