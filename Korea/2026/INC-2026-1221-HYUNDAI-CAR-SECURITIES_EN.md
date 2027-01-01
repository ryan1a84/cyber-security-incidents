# [Incident Record] Hyundai Motor Securities (현대차증권) (non-login lookup on mobile website)

> Summary: 19,225 customers' account numbers, addresses, encrypted resident ID numbers and account passwords. Repeated abnormal access to the non-login lookup service on the mobile website.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1221-HYUNDAI-CAR-SECURITIES |
| Target | Hyundai Motor Securities (현대차증권) (non-login lookup on mobile website) |
| Category | Domestic |
| Occurred | 12.18 |
| Disclosed | 12.21 |
| Type | Abuse of non-login lookup |
| Damage | 19,225 customers; account numbers, addresses, encrypted resident ID numbers and account passwords |
| Cause | Repeated abnormal access in a short time to the non-login lookup service; method undisclosed |
| Impact Scale | Large |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-22 |

## 1. Incident Overview

- 12.18 around 23:00: Repeated abnormal access in a short time began against the non-login customer lookup service on the mobile website. About 30 minutes later the company spotted it and blocked the IP. [Reported]
- 12.19 around 15:30: A system check confirmed that customer data had leaked. [Reported]
- 12.20 from 14:05: The website was suspended. [Reported]
- 12.21: The CEO posted a notice and customers were told by text. For 19,225 customers, some of these leaked: user ID, account number, Korean and English name, date of birth, mobile and home phone, detailed home address, email, resident ID number (encrypted) and account password (encrypted). It reported to the Financial Supervisory Service and others, and said the data alone cannot be used for financial transactions. [Reported]

## 2. Attack Techniques

- Repeated abnormal access in a short time was attempted against the non-login lookup service on the mobile website. The exploited flaw and exact method were not disclosed. [Reported] ([Boannews, 현대차증권, 외부 해킹 시도로 개인정보 유출... 긴급 차단·보상 추진 (2026.12.21)](http://www.boannews.com/news/articleView.html?idxno=148140))
- Data on about 19,000 people left even though the IP was blocked within about 30 minutes, which raised questions about limits on repeated lookups and bulk-lookup detection. [Reported] ([IT Daily, 현대차증권, ‘비로그인 조회’ 서비스서 해킹…홈페이지까지 멈췄다 (2026.12.21)](https://www.itdaily.kr/news/articleView.html?idxno=243840))
- Where we looked: Boannews, Womaneconomy and IT Daily reports. The company's original notice was not obtained.

## 3. Prevention Checkpoints

- **Non-login lookup:** Return as few fields as possible on screens reachable without identity checks, and cut off repeated lookups from one source by request count. (based on inferred path)
- **Detection:** Set a rule to stop the service at once, not just block the IP, when lookup responses rise above normal. Here a large leak happened in the 30 minutes before blocking.

## References

- Boannews (보안뉴스), 현대차증권, 외부 해킹 시도로 개인정보 유출... 긴급 차단·보상 추진 (2026.12.21): http://www.boannews.com/news/articleView.html?idxno=148140
- Womaneconomy (여성경제신문), 현대차증권 고객 1만 9225명 정보 유출···계좌번호까지 샜다 (2026.12.21): https://www.womaneconomy.co.kr/news/articleView.html?idxno=262608
- IT Daily (아이티데일리), 현대차증권, ‘비로그인 조회’ 서비스서 해킹…홈페이지까지 멈췄다 (2026.12.21): https://www.itdaily.kr/news/articleView.html?idxno=243840

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
