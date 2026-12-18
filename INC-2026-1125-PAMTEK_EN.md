# [Incident Record] Pamtek (팸텍) (Business system server)

> Summary: Possible leak of shareholder and former employee information (including resident registration numbers). Ransomware attack on a business system server; intrusion path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1125-PAMTEK |
| Target | Pamtek (Business system server) |
| Category | Domestic |
| Occurred | 11.23 |
| Disclosed | 11.25 |
| Type | Ransomware |
| Damage | Possible leak of shareholder and former employee information (including resident registration numbers) |
| Cause | Ransomware attack on a business system server; intrusion path undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 11.23: An external attacker carried out a ransomware attack targeting a business system server, and the company became aware of it the same day. [Reported]
- 11.25: The company posted a notice of possible leak and an apology on its website. Those affected are shareholders as of quarter-end (name, address, number of shares held) and employees of Pamtek and its affiliates (name, employee ID number, resident registration number, address, mobile phone number, email). [Reported]
- 11.26: The company said an actual leak had not yet been confirmed, and that it had reported to the PIPC and KISA, blocked the attacker's access and changed passwords. Boannews reported current and former employees; Dailysecu reported former employees. [Reported]

## 2. Attack Techniques

- The target was a business system server; the ransomware name, attack group and initial intrusion path were not disclosed. [Reported] ([Dailysecu (데일리시큐), KOSDAQ-listed Pamtek hit by ransomware attack… reports shareholder and employee personal data leak to KISA (2026.11.26)](https://www.dailysecu.com/news/articleView.html?idxno=209775))
- The company said that as follow-up it strengthened two-factor authentication and access monitoring. [Reported] ([Boannews (보안뉴스), Semiconductor equipment maker 'Pamtek' hit by ransomware... possible personal data leak raised (2026.11.26)](https://www.boannews.com/news/articleView.html?idxno=147577))
- Beyond the above, the intrusion method and vulnerability type are undisclosed.
  - Where we looked: Dailysecu; Boannews; company notice (unconfirmed)

## 3. Prevention Checkpoints

- **Cause undisclosed:** First check whether multi-factor authentication is applied to remote access (VPN/RDP) accounts and the patch status of externally exposed equipment.
- **Cause undisclosed:** Destroy HR information past its retention period, such as resident registration numbers of former employees, and separate the shareholder register and HR DB from business servers.

## References

- Dailysecu, KOSDAQ-listed Pamtek hit by ransomware attack… reports shareholder and employee personal data leak to KISA (2026.11.26): https://www.dailysecu.com/news/articleView.html?idxno=209775
- Boannews, Semiconductor equipment maker 'Pamtek' hit by ransomware... possible personal data leak raised (2026.11.26): https://www.boannews.com/news/articleView.html?idxno=147577

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
