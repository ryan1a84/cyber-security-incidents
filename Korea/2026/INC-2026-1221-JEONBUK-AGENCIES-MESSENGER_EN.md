# [Incident Record] 9 agencies funded by Jeonbuk State (전북특별자치도 산하 출연기관) (shared public-agency work system, messenger server)

> Summary: Possible leak of ID, email and phone for about 500 users. Unauthorized access to the messenger server of a shared work system; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1221-JEONBUK-AGENCIES-MESSENGER |
| Target | 9 agencies funded by Jeonbuk State (전북특별자치도 산하 출연기관) (shared public-agency work system, messenger server) |
| Category | Domestic |
| Occurred | 12.18 (detected) |
| Disclosed | 12.21 |
| Type | Unauthorized access to work messenger server |
| Damage | Possible leak of ID, email and phone for about 500 users |
| Cause | Unauthorized access to messenger server, memory and DB queried, config file changed; path undisclosed |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-22 |

## 1. Incident Overview

- 12.18 around 20:53: The breach was detected in a shared public-agency work system (on Kakao Cloud; budget, accounting, HR, e-documents, messenger) used by 9 agencies funded by Jeonbuk State. When it started was not disclosed. [Reported]
- 12.18: Networks and systems were separated and blocked, logs were secured and admin passwords changed. It reported to KISA, the Ministry of the Interior and Safety and the PIPC. A response team was formed on 12.19. [Reported]
- 12.21: The province announced it and sent leak notices. Email, phone number and ID of about 500 users may have leaked. The 9 agencies were not named in reports. [Reported]

## 2. Attack Techniques

- An outside attacker is believed to have accessed the messenger server without authorization and queried server memory and database data. A system configuration file was also found to have been changed. The intrusion path was not disclosed. [Reported] ([Jeonbuk Domin Ilbo, 전북자치도 산하 공공기관 9곳 업무시스템 해킹 (2026.12.21)](https://www.domin.co.kr/news/articleView.html?idxno=1579548))
- Where we looked: Jeonbuk Domin Ilbo and News1 reports. The province's press release itself was not obtained.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by checking whether the messenger server of a work system shared by many agencies is exposed to the internet, and its admin accounts.
- **Change detection:** Monitor server configuration files and alert at once on changes. Here the config change was found afterwards.

## References

- Jeonbuk Domin Ilbo (전북도민일보), 전북자치도 산하 공공기관 9곳 업무시스템 해킹 (2026.12.21): https://www.domin.co.kr/news/articleView.html?idxno=1579548
- News1 (뉴스1), 전북도 산하 9개 기관 해킹 피해…"500여명 개인정보 유출 가능성" (2026.12.21): https://www.news1.kr/local/jeonbuk/6394089

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
