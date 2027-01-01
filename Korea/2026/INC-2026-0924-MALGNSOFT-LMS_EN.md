# [Incident Record] Malgnsoft (맑은소프트) (education LMS)

> Summary: About 20 client organizations, about 2.37 million records reported leaked. Intrusion into multi-tenant cloud LMS server, backdoor installed, then DB exfiltrated.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0924-MALGNSOFT-LMS |
| Target | Malgnsoft (education LMS) |
| Category | Domestic |
| Occurred | 9.19~9.20 |
| Disclosed | 9.24 |
| Type | Supply chain (outsourced processor) |
| Damage | About 20 client organizations, about 2.37 million records reported leaked |
| Cause | Intrusion into multi-tenant cloud LMS server, backdoor installed, then DB exfiltrated |
| Impact Scale | Large |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-15 |

## 1. Incident Overview

- Intrusion into multi-tenant cloud LMS server, backdoor installed, then DB exfiltrated
- 9.19 server intrusion, 9.20 personal data exfiltrated, 9.22 detected via abnormal SMS sending [Reported]
- Attacker IPs blocked, backdoor removed, server and integration keys replaced, two-factor authentication for administrators [Official]
- PIPC received reports on 9.22, 9.24, 9.29; investigation launched 9.30 and classified as a major case [Reported]

### Downstream/chain impact and follow-up notices

- 9.25: Client Seoul Volunteer Center (서울시자원봉사센터) also announced that V-Class member data was leaked in the 9.19~21 intrusion; in November clarification material, the Seoul Metropolitan Government said resident registration numbers and financial data were not collected and thus not leaked, and that it reported to PIPC and KISA on 9.22 (about 29,550 people per reports citing a city council member's material). [Official]
- 9.29: The Anti-Corruption and Civil Rights Commission (국민권익위원회) also received notice (9.28) that old data its training institute's learning management system contractor had not destroyed after a system replacement (2025) was leaked in the hack; it notified about 100,000-plus users and reported to PIPC (contractor name undisclosed). [Reported]
- 10.13: It was reported that the Malgnsoft hack also leaked names, affiliations, dates of birth, addresses, emails, IDs, and passwords of about 40,000 users of the Korea Authority of Educational Facility Safety (한국교육시설안전원) online training system. [Reported]

## 2. Attack Techniques

- The company explained that multiple clients were affected by a vulnerability in the same system. [Official] ([Minju Shinmun (민주신문), Malgnsoft hack hits at least 15 organizations (2026.9.29)](http://www.iminju.net/news/articleView.html?idxno=170108))
- The breach was recognized on September 22 when the SMS sending agency reported abnormal sending. [Reported] ([Minju Shinmun, Malgnsoft hack hits at least 15 organizations (2026.9.29)](http://www.iminju.net/news/articleView.html?idxno=170108))
- All server access keys and SMS, payment, and authentication integration keys were replaced. [Official] ([Minju Shinmun, Malgnsoft hack hits at least 15 organizations (2026.9.29)](http://www.iminju.net/news/articleView.html?idxno=170108))
- An old DB of the Anti-Corruption and Civil Rights Commission training platform (about 100,000 people) that should have been destroyed after a system replacement was also leaked. [Reported] ([Financial News (파이낸셜뉴스), ACRC hacked too… failure to destroy data after system replacement to blame (2026.10.6)](https://www.fnnews.com/news/202610062331193253))
- Right after the leak, spam texts impersonating the Korea Information Security Education Center (한국정보보호교육센터) were observed. [Reported] ([SBS Biz, Even the organization entrusted with KISA security training was breached… impersonation texts too (2026.9.29)](https://biz.sbs.co.kr/amp/article/20000337297))

## 3. Prevention Checkpoints

- **Administrator access:** Apply two-factor authentication to LMS server administrator access.
- **SMS volume:** Catch spikes in integrated SMS sending with in-house alerts before the agency notifies.
- **Old DB:** Destroy the ACRC training platform DB left over after the system replacement.

## References

- Minju Shinmun, Malgnsoft hack hits at least 15 organizations (2026.9.29): http://www.iminju.net/news/articleView.html?idxno=170108
- Yonhap News (연합뉴스) (published in Financial News), 2.37 million personal data records reported leaked in Malgnsoft hack… about 20 affected organizations (2026.10.13): https://fnnews.com/news/202610130601397826
- Financial News, ACRC hacked too… failure to destroy data after system replacement to blame (2026.10.6): https://www.fnnews.com/news/202610062331193253
- SBS Biz, Even the organization entrusted with KISA security training was breached… impersonation texts too (2026.9.29): https://biz.sbs.co.kr/amp/article/20000337297
- Seoul Media Hub (서울시 미디어허브), [Seoul Fact Briefing] Seoul activates personal data breach response system jointly with Seoul Volunteer Center… (2026.11): https://mediahub.seoul.go.kr/archives/2019943
- Dailysecu (데일리시큐), ACRC leaks personal data of 100,000-plus people… failure to destroy existing data after system replacement to blame (2026.10.8): https://www.dailysecu.com/news/articleView.html?idxno=208787
- SBS Biz, 'Malgnsoft' 2.37 million records reported leaked… PIPC classifies as 'major case' (2026.10.13): https://biz.sbs.co.kr/amp/article/20000339565

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2, 3.8, 4.5
