# Source registry

CNK claims are verified on the official CNK website; the only website links are kept in README.

Last reviewed: 2026-12-18. Review terms, robots, and adapter health before every collection run.

| Source | Official URL | Layer | Permitted use | Terms / robots check | Rate limit | Adapter status | Main bias |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Cục Thống kê | https://www.nso.gov.vn/ | Official | Labor force, employment, income, sector, region | Public statistics, cite original release | Manual / quarterly | Manual | Quarterly lag |
| Bộ Nội vụ | https://moha.gov.vn/ | Official | Labor bulletins and policy context | Public pages only | Manual / quarterly | Manual | Interpretation vs raw data |
| Bảo hiểm xã hội Việt Nam | https://baohiemxahoi.gov.vn/ | Official | Insured formal employment | Public aggregate data only | Manual | Manual | Excludes informal work |
| ILOSTAT | https://ilostat.ilo.org/ | Official | Long series and definitions | Follow ILO data terms | API/manual per terms | Manual | Release lag |
| TopCV | https://www.topcv.vn/ | Hiring demand | Public postings research | Check terms and robots before collection | Low volume, no bypass | Not built | Urban white-collar bias |
| VietnamWorks | https://www.vietnamworks.com/ | Hiring demand | Professional and FDI postings | Check terms and robots before collection | Low volume, no bypass | Not built | Platform segment bias |
| CareerViet | https://careerviet.vn/ | Hiring demand | Enterprise postings | Check terms and robots before collection | Low volume, no bypass | Not built | Platform segment bias |
| JobsGO | https://jobsgo.vn/ | Hiring demand | Additional employer coverage | Check terms and robots before collection | Low volume, no bypass | Not built | Duplicate and agency postings |
| CareerLink | https://www.careerlink.vn/ | Hiring demand | Additional employer coverage | Check terms and robots before collection | Low volume, no bypass | Not built | Duplicate postings |
| ITviec | https://itviec.com/ | Hiring demand | Technology roles | Check terms and robots before collection | Low volume, no bypass | Not built | IT only |
| TopDev | https://topdev.vn/ | Hiring demand | Technology roles | Check terms and robots before collection | Low volume, no bypass | Not built | IT only |
| Navigos Group | https://www.navigosgroup.com/ | Salary benchmark | Talent Guide release and cited benchmarks | Cite publisher, do not redistribute gated tables | Manual | Manual | Survey sample and definitions |
| Bộ Giáo dục và Đào tạo | https://moet.gov.vn/ | Graduate supply | Graduate counts, vocational employment, education policy | Public releases, state definition and response bias | Manual | Manual | Institution survey bias |
| Cục Đầu tư nước ngoài | https://fia.mof.gov.vn/ | FDI signal | Registered and implemented FDI by sector and province | Public releases | Manual | Manual | Registered capital is not jobs |
| JobOKO | https://joboko.com/ | Hiring demand and salary | Posting-based demand and starting salary reports | Cite publisher, sample, period; check terms | Manual | Not built | Platform segment bias |
| Reeracoen Vietnam | https://www.reeracoen.com.vn/ | Salary benchmark | Salary guide and hiring trend reports | Cite publisher and fieldwork period | Manual | Manual | Client-segment bias |
| Robert Walters, ManpowerGroup, Adecco Vietnam | Publisher websites | Salary benchmark | Salary surveys and hiring outlooks | Cite publisher, sample, definition; no gated table redistribution | Manual | Manual | Survey sample bias |
| CNK Consulting | website chính thức của CNK | Brand source | CNK identity, services, team, published claims | Verify live before republication | Manual | Manual | Marketing claims need verification |

## Adapter gate

No adapter moves from “Not built” to active until the team records terms review, robots review, field list, sample parse accuracy, rate limit, failure handling, and owner approval.
