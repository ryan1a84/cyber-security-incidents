# [Incident Record] Mindfree (GEPPY campaign and inquiry form service, Japan)

> Summary: Data on 105,190 users of 23 client companies; 53,220 gift codes and similar. Authentication flaw in the form builder exposed external database credentials.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1218-MINDFREE-GEPPY |
| Target | Mindfree (GEPPY campaign and inquiry form service, Japan) |
| Category | Overseas |
| Occurred | 12.13-12.14 |
| Disclosed | 12.18 |
| Type | Supply chain |
| Damage | Data on 105,190 users of 23 client companies; 53,220 gift codes and similar |
| Cause | Authentication flaw in the form builder exposed external database credentials |
| Impact Scale | Large |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- Mindfree confirmed that data was taken from the inquiry-related service of GEPPY. Its first report on December 18 had spoken only of a possibility. [Official]
- The attacker took 166,831 records from 67 forms of 23 client companies, covering 105,190 users. For 36,499 of them the data includes at least one of name, address, phone, email or birth date. [Official]
- It also includes 244 attached images such as receipts and 53,220 gift codes and similar prize records. There is no card data, and the notice does not name the clients. [Official]

## 2. Attack Techniques

- The attacker got in through an authentication flaw in the form builder and obtained external database login details written in the form settings. [Official] ([Mindfree, second report on unauthorized access to the GEPPY inquiry service (2026.12)](https://mindfree.jp/news/98120/))
- At 20:50 on December 13 it logged in to the external database with those details and downloaded data and images from 21:56 until 04:34 the next day. [Official] ([Mindfree, second report on unauthorized access to the GEPPY inquiry service (2026.12)](https://mindfree.jp/news/98120/))
- On December 16, after the first flaw was fixed, the same attacker came back through another flaw and took the form list and some settings. [Official] ([Mindfree, second report on unauthorized access to the GEPPY inquiry service (2026.12)](https://mindfree.jp/news/98120/))
- Where we looked: Mindfree second report.

## 3. Prevention Checkpoints

- **Move database secrets:** Keep database passwords out of form settings and read them only from a secrets store.
- **Restrict the external database:** Allow the external database only from service server IPs and use accounts without admin rights.
- **Take the feature down:** Keep an exploited feature offline until a full review is done, so attackers cannot return through another flaw.

## References

- Mindfree, second report on unauthorized access to the GEPPY inquiry service (2026.12.24): https://mindfree.jp/news/98120/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
