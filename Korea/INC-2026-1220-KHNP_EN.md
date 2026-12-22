# [Incident Record] Korea Hydro & Nuclear Power (한국수력원자력) (Qualified Supplier Management System website)

> Summary: 16,993 current and former employees' names, employee numbers, departments and past extension numbers. Employee data queried through an authentication flaw in the internet-facing Qualified Supplier Management System.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1220-KHNP |
| Target | Korea Hydro & Nuclear Power (한국수력원자력) (Qualified Supplier Management System website) |
| Category | Domestic |
| Occurred | 12.12 |
| Disclosed | 12.20 |
| Type | Web authentication flaw |
| Damage | 16,993 current and former employees; name, employee number, department, past extension number |
| Cause | Employee data queried through an authentication flaw in the supplier management website |
| Impact Scale | Medium |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-23 |

## 1. Incident Overview

- 12.12 around 08:43: An attacker queried current and former employee data through an authentication flaw in the Qualified Supplier Management System (유자격공급자관리시스템) website on KHNP's internet network. [Reported] (Newsis, Dailysecu, BusinessPlus)
- 12.17 around 19:50: The breach was found during an emergency security check requested by the government, five days after it happened. [Reported]
- The leaked fields are name, employee number, department and past extension number. BusinessPlus reported that 7 of the employees also had personal mobile numbers exposed. [Reported]
- KHNP blocked the attacking IP range, shut the service down, reported to the authorities and notified affected employees individually. It is checking all of its external internet services. [Reported]
- It said vendor data, resident registration numbers, addresses and core nuclear technology did not leak, and that plant control networks are physically separated and were not affected. [Reported]
- Reports differ on the system name. Yonhap and Boannews call it the "e-procurement web system"; Newsis, Dailysecu and BusinessPlus call it the Qualified Supplier Management System. Yonhap and Boannews give about 17,000 people; the others give 16,993. This record follows the more specific figures. [Reported]
- In the same week K-water (한국수자원공사) also confirmed a leak from internet services including e-procurement (INC-2026-1218-KWATER). No link between the two has been reported. [Inferred]

## 2. Attack Techniques

- The attacker used an authentication flaw in the internet-facing Qualified Supplier Management System website to query employee data. The flaw type and details were not disclosed. [Reported] ([Financial News (Newsis), 한수원 임직원·퇴직자 1.7만명 개인정보 유출 (2026.12.20)](https://www.fnnews.com/news/202612201757112400), [Dailysecu (2026.12.21)](https://www.dailysecu.com/news/articleView.html?idxno=210385))
- Where we looked: reports by Yonhap, Newsis, Boannews, Dailysecu, BusinessPlus and SBS Biz, and the KHNP website. No public KHNP statement was found. Newsis relayed, citing industry sources, an internal notice KHNP sent to employees.

## 3. Prevention Checkpoints

- **Supplier management and e-procurement authentication:** Re-check authentication and permissions on the server for every lookup, and block requests from external supplier screens for employee data.
- **Detection:** Alert at once on bulk employee lookups through external web services. This one was found five days later by a government-requested inspection.

## References

- Financial News (Newsis), 한수원 임직원·퇴직자 1.7만명 개인정보 유출…"원전 제어망은 이상無" (2026.12.20 17:56): https://www.fnnews.com/news/202612201757112400
- Korean Center (Yonhap), 한수원, 직원 정보 일부 유출…"원전 제어망은 해킹 불가"(종합) (2026.12.20): https://www.koreancenter.or.kr/news/articleView.html?idxno=1456938
- Boannews (보안뉴스), KHNP system breach leaks data of 17,000 employees... e-procurement authentication flaw targeted (2026.12.20): http://www.boannews.com/news/articleView.html?idxno=148117
- BusinessPlus (비즈니스플러스), 한국수력원자력 외부 조달망 뚫렸다…임직원 1만6993명 정보 유출 (2026.12.20): https://www.businessplus.kr/news/articleView.html?idxno=121767
- Dailysecu (데일리시큐), 한수원 1만7천명·산업인력공단 8만명 개인정보 유출…공공기관 해킹 잇따라 (2026.12.21): https://www.dailysecu.com/news/articleView.html?idxno=210385

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
