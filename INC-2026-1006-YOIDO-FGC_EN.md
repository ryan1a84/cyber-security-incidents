# [Incident Record] Yoido Full Gospel Church (여의도순복음교회) (ERP, member data)

> Summary: Names and dates of birth of about 850,000 members; 2,629 records of resident registration number change history. ERP server taken over via web shell, then spread to DB admin privileges and file servers.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1006-YOIDO-FGC |
| Target | Yoido Full Gospel Church (ERP, member data) |
| Category | Domestic |
| Occurred | Undisclosed |
| Disclosed | 10.6 |
| Type | Web shell intrusion, internal lateral movement |
| Damage | Names and dates of birth of about 850,000 members; 2,629 records of resident registration number change history |
| Cause | ERP server taken over via web shell, then spread to DB admin privileges and file servers |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Direct web/API attack (inferred) |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 10.6: KISA notified the church of a suspected breach at 3 p.m., and on the same day Oasis Security (오아시스시큐리티) announced it had found 47.3GB on an overseas attacker server, including about 960,000 member records, about 330,000 offering records and about 68,000 electronic approval records. [Reported]
- 10.7: The church blocked external access at 1 a.m. and changed server passwords, and announced that the member data change history, containing names and dates of birth of about 850,000 people plus 2,629 resident registration number changes, 3,964 phone numbers and 7,202 addresses, was suspected of having been leaked. [Reported]
- 10.7: It explained that 6 of the 7 files suspected of being leaked, and the offering records, contained no personal data, and said it was replacing its firewall and conducting a vulnerability analysis. [Reported]

## 2. Attack Techniques

- The attacker planted a web shell to access the ERP server (the web shell upload path is undisclosed). [Reported] ([ZDNet Korea (지디넷코리아), report on Oasis Security's analysis of hacking of two megachurches (title unconfirmed) (2026.10.6)](https://zdnet.co.kr/view?no=20261006215537))
- After gaining sysadmin privileges on the MSSQL DB, the attacker moved to linked internal systems. [Reported] ([ZDNet Korea, report on Oasis Security's analysis of hacking of two megachurches (title unconfirmed) (2026.10.6)](https://zdnet.co.kr/view?no=20261006215537))
- Using account credentials found in internal configuration files, the attacker accessed the NAS and file servers via SMB shares, and exfiltrated data gathered internally to an external MinIO server. [Reported] ([ZDNet Korea, report on Oasis Security's analysis of hacking of two megachurches (title unconfirmed) (2026.10.6)](https://zdnet.co.kr/view?no=20261006215537))
- KISA first identified signs of the breach and notified the church. [Reported] ([Yonhap News (연합뉴스) (republished by Supple), Yoido Full Gospel Church: "Suspected leak of names, dates of birth, etc. of 850,000 members" (2026.10.7)](https://supple.kr/news/cmuxeyr3h001jmf271ytuu4bo))

## 3. Prevention Checkpoints

- **ERP web service:** Block file upload/write permissions in the web root and run web shell detection regularly (based on inferred path).
- **Lateral movement:** Move plaintext DB/SMB accounts in configuration files to a secrets management tool, and minimize DB sysadmin privileges and file server access.
- **Exfiltration detection:** Block and alert on large transfers from servers to external object storage.

## References

- ZDNet Korea, report on Oasis Security's analysis of hacking of two megachurches (title unconfirmed) (2026.10.6): https://zdnet.co.kr/view?no=20261006215537
- Yonhap News (republished by Supple), Yoido Full Gospel Church: "Suspected leak of names, dates of birth, etc. of 850,000 members" (2026.10.7): https://supple.kr/news/cmuxeyr3h001jmf271ytuu4bo
- SBS Biz, Signs of hacking at two large Seoul churches too… victims move toward lawsuits (2026.10.7): https://biz.sbs.co.kr/amp/article/20000338817
- Digital Daily (디지털데일리), Two megachurches also hit in chain hacking… "even congregant data and offering records stolen" (2026.10.7): https://www.ddaily.co.kr/page/view/2026100707544149186

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
