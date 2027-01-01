# [Incident Record] Jeju City Gas (제주도시가스) (information system)

> Summary: Possible leak of customer information and automatic transfer accounts; scale undisclosed. Ransomware after intrusion by an unauthorized outsider; intrusion path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1211-JEJU-CITYGAS |
| Target | Jeju City Gas (information system) |
| Category | Domestic |
| Occurred | 12.10 |
| Disclosed | 12.11 |
| Type | Ransomware |
| Damage | Possible leak of customer information and automatic transfer accounts; scale undisclosed |
| Cause | Ransomware after intrusion by an unauthorized outsider; intrusion path undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 12.10: At around 10 p.m., an unauthorized outsider intruded into the information system and carried out a ransomware attack. [Reported]
- 12.11: In a notice titled 'Notice of (possible) personal data leak and apology', the company stated that names, dates of birth, contact numbers, addresses, customer numbers, business registration numbers, usage and payment records, and for automatic transfer customers the bank name, account number and account holder information, may have been leaked. It said items per customer are hard to identify, and did not disclose whether data was actually exfiltrated or how many people were affected. [Reported]
- 12.11: It said it blocked the attacking IPs, isolated infected systems, reported to the Personal Information Protection Commission (PIPC) and KISA, and planned to request a police investigation. [Reported]

## 2. Attack Techniques

- It was a ransomware attack in which an unauthorized outsider intruded into the information system; the initial intrusion path, ransomware type and attacking group were not disclosed. [Reported] ([Dailysecu (데일리시큐), Jeju City Gas hit by ransomware attack… possible leak of customer personal data and automatic transfer account information (2026.12.15)](https://www.dailysecu.com/news/articleView.html?idxno=210250))
- Beyond the above, the intrusion method and vulnerability type are undisclosed.
  - Where we looked: Dailysecu original article; no company notice or regulator link in the article body

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by checking two-factor authentication on remote access (VPN, RDP) accounts and the patch status of externally exposed equipment.
- **Cause undisclosed:** Confirm network separation between the customer information system and the gas supply and control systems, and regularly drill offline backup recovery.
- **Cause undisclosed:** Encrypt automatic transfer account information separately, and keep warning customers about phishing impersonating bills or refunds.

## References

- Dailysecu, Jeju City Gas hit by ransomware attack… possible leak of customer personal data and automatic transfer account information (2026.12.15): https://www.dailysecu.com/news/articleView.html?idxno=210250

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
