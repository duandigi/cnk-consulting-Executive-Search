# cnk-consulting-Executive Search

Dự án nghiên cứu thị trường công khai phục vụ **Team CNK Consulting Việt Nam**, do **Duẩn Digi** làm.

Tên hiển thị: **cnk-consulting-Executive Search**. Tên kỹ thuật trên GitHub: `cnk-consulting-Executive-Search` vì GitHub không dùng khoảng trắng trong tên repo.

Trạng thái: repo công khai trên GitHub tại https://github.com/duandigi/cnk-consulting-Executive-Search. Giấy phép: MIT, xem `LICENSE`. Nội dung gốc của CNK được dùng lại theo MIT; số liệu và tài liệu của bên thứ ba vẫn thuộc chủ sở hữu của chúng.

Source website: https://cnk-consulting.com.vn/

Executive search services: https://cnk-consulting.com.vn/services/executive-search-services/

## Mô tả chuẩn SEO

cnk-consulting-Executive Search là dự án nghiên cứu thị trường executive search, headhunting và tuyển dụng nhân sự cấp cao tại Việt Nam, phục vụ Team CNK Consulting Việt Nam và do Duẩn Digi xây dựng. Repo cung cấp skill nghiên cứu, taxonomy nghề nghiệp, phương pháp benchmark lương quản lý, talent mapping, phân tích nhu cầu tuyển dụng FDI, đánh giá độ khan hiếm nhân tài và playbook cho vị trí khó tuyển, vị trí bảo mật, giám đốc, chuyên gia và C-level. Dữ liệu nghiên cứu tách rõ thống kê lao động chính thức, nhu cầu tuyển dụng từ tin đăng và benchmark lương khảo sát, kèm kiểm chứng nguồn, QA độc lập và quy tắc bảo mật khách hàng, ứng viên. Nguồn: website chính thức của CNK.

## Purpose

This repository supports research for executive search, headhunting, senior recruitment, salary benchmarking, talent mapping, competitor hiring analysis, and hard-to-fill roles in Vietnam.

It is designed to help the CNK team answer practical questions with evidence:

- Which employers are hiring managers, specialists, directors, and C-level leaders?
- Which roles and skills are scarce in each industry and location?
- What salary band is realistic by function, seniority, industry, location, company type, and language requirement?
- Where does suitable talent sit, including adjacent industries and FDI talent pools?
- How should a client brief be adjusted when salary, location, language, or must-have experience makes a search difficult?

## Scope

- Managers, department heads, directors, C-level leaders, specialists, and hard-to-fill or confidential roles.
- FDI and Vietnamese companies.
- Manufacturing, industrial, automotive, electronics, logistics and supply chain, technology, pharmaceuticals and healthcare, banking and finance, sales, and corporate functions.
- Vietnam domestic labor market and recruitment demand.

General labour and mass volume hiring are outside the default scope unless the CNK team expands a specific brief.

## Skill

The dedicated research skill is stored in:

`skills/cnk_consulting_executive_search/SKILL.md`

It defines source hierarchy, research workflow, salary benchmark rules, talent-scarcity evidence, output formats, confidentiality rules, and quality gates.

## Repository structure

- `skills/cnk_consulting_executive_search/` — master skill named cnk-consulting-Executive Search.
- `skills/modules/` — 15 specialist modules from market intelligence to candidate persona, psychology and culture.
- `docs/` — learning log, architecture, source registry, roadmap, GitHub metadata, and playbooks.
- `taxonomy/` — Vietnamese and English function, seniority, industry, and location taxonomy.
- `templates/` — client brief, salary benchmark, talent map, scarcity feasibility, competitor matrix, QA checklist and QA scorecard.
- `scripts/` — original schema validator, salary benchmark, scarcity score, competition score, taxonomy precision, and consistency check tools.
- `examples/` — dữ liệu synthetic ghi rõ để test công cụ, báo cáo mẫu 01 và bài test 02 về việc làm sinh viên mới ra trường.
- `tests/` — test tự động cho validator, salary benchmark và scarcity score.
- `evals/` — bộ case đánh giá hành vi skill sau mỗi lần nâng cấp.
- `data/` — data dictionary only. Do not commit confidential client or candidate data.
- `reports/` — report template and approved public outputs.

## Source and attribution rules

- Cite the official CNK website as the source website for CNK identity, services, team, process, and published claims.
- Verify current CNK claims on the live website before republication.
- Cite original sources for labor statistics, salary benchmarks, and hiring-demand evidence.
- Do not copy third-party code, datasets, text, or files into this repository unless license, attribution, security review, and owner approval are documented.
- Never commit confidential client names, candidate profiles, private contact details, non-public fees, shortlists, or search strategy for a confidential assignment.

## Built by

Duẩn Digi for Team CNK Consulting Việt Nam.

## Cách chạy công cụ

Kiểm tra dữ liệu sạch:

```bash
python3 scripts/validate_jobs_csv.py examples/synthetic-jobs.csv
```

Tính salary benchmark theo phân khúc comparable:

```bash
python3 scripts/salary_benchmark.py examples/synthetic-jobs.csv
```

Tính điểm khan hiếm theo thang 8 tín hiệu của module 07 (thiếu tín hiệu thì ghi `missing`, không ghi 0):

```bash
python3 scripts/scarcity_score.py, `scripts/forecast_registry.py`, `scripts/taxonomy_precision.py`, `scripts/competition_score.py` --employer-demand 4 --repost-persistence 4 --salary-pressure 3 --language-certification 4 --supply-depth 3 --location-constraint 2 --scope-specificity 3 --competitor-intensity 3
```

Chạy test:

```bash
python3 -m unittest discover -s tests
```

Kiểm tra đồng bộ skill và learning log:

```bash
python3 scripts/check_consistency.py
```

Báo cáo mẫu đầu tiên: `examples/bao-cao-mau-01-thi-truong-quan-ly-2026-12-18.md`. Đây là bản mẫu nội bộ, chưa phải bản công bố chính thức của CNK.
