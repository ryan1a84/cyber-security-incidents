# [Incident Record] Arara (email delivery SaaS, Japan)

> Summary: About 81.33 million email addresses of client companies' members. Exploitation of a web server vulnerability and system environment issues.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1029-ARARA |
| Target | Arara (email delivery SaaS, Japan) |
| Category | Overseas |
| Occurred | 10.28 (detected) |
| Disclosed | 10.29 |
| Type | Supply chain |
| Damage | About 81.33 million email addresses of client companies' members |
| Cause | Exploitation of a web server vulnerability and system environment issues |
| Impact Scale | Large |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Patching (inferred) |
| ATT&CK Initial Access | T1190 (inferred) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2027-01-01 |

## 1. Incident Overview

- Unauthorized access to some servers of the email delivery service "Arara Message" was confirmed on October 28 and disclosed on October 29 [Official].
- 81,329,467 email addresses of client companies' members were taken [Reported].
- Knock-on damage: 62,863 email addresses of Japan Cabinet Office newsletter subscribers (disclosed 11.11) and 144,364 at Giftpad (disclosed 11.11). [Reported]
- On 12.24 the Cabinet Office put unique addresses at 61,751. Kumagaya City lost 2,319 emails of people booking My Number Card pickup, via system operator TKC. [Official/Reported]
- Booking site Asoview lost 15,821,184 member records (disclosed 11.3), including names, birth dates, phones and purchase history. [Reported]

## 2. Attack Techniques

- A third party exploited a web server vulnerability and issues in the system environment. [Official] ([ScanNetSecurity, Unauthorized access to email delivery service "Arara Message," 81,329,467 email addresses leaked (2026.11.12)](https://scan.netsecurity.ne.jp/article/2026/11/12/56759.html))
- In the second report, the number of affected servers grew and client member data was exfiltrated. [Reported] ([ScanNetSecurity, Unauthorized access to email delivery service "Arara Message," 81,329,467 email addresses leaked (2026.11.12)](https://scan.netsecurity.ne.jp/article/2026/11/12/56759.html))
- The vulnerability type and how it spread between servers were not disclosed. [Reported] ([ScanNetSecurity, Unauthorized access to email delivery service "Arara Message," 81,329,467 email addresses leaked (2026.11.12)](https://scan.netsecurity.ne.jp/article/2026/11/12/56759.html))

## 3. Prevention Checkpoints

- **Web server:** Check the patch status of delivery system web servers and block admin screens from outside. (based on inferred path)
- **Lateral movement between servers:** Allow only necessary traffic from web servers to member DB servers.
- **Client companies:** Have the outsourced delivery provider delete address lists after sending.

## References

- ScanNetSecurity, Unauthorized access to email delivery service "Arara Message," 81,329,467 email addresses leaked (2026.11.12): https://scan.netsecurity.ne.jp/article/2026/11/12/56759.html
- Cyber Security Lab, 内閣府が利用するメール配信サービスに不正アクセス被害 (2026.11.12): https://www.gate02.ne.jp/lab/incident-news/cabinet-office-20261112/
- Security Lab, ギフトパッドにサイバー攻撃 (2026.12.10): https://rocket-boys.co.jp/security-measures-lab/giftpad-traffic-digital-ticket-data-breach-42492-20261210/
- Kumagaya City, leak of My Number Card booking emails (2026.12.25): https://www.city.kumagaya.lg.jp/kurashi/tetsuzuki/1002723/1009192.html
- Kankeijinko, data leak news list (2026.12.27, citing the Cabinet Office): https://kankeijinko.jp/mynaportal-data-leak/data-breach-news/
- Travel Voice, about 15.82 million Asoview customer records leaked (Japanese) (2026.11.4): https://www.travelvoice.jp/20261104-160788

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
