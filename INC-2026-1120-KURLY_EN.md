# [Incident Record] Kurly (컬리) (business system, Kurly Curators)

> Summary: 10,699 curators, some resident registration and account numbers. Unauthorized access to a business system with stolen credentials.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1120-KURLY |
| Target | Kurly (business system, Kurly Curators) |
| Category | Domestic |
| Occurred | 11.17 |
| Disclosed | 11.20 |
| Type | Credential theft |
| Damage | 10,699 curators, some resident registration and account numbers |
| Cause | Unauthorized access to a business system with stolen credentials |
| Impact Scale | Large |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Accounts/keys/sessions |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 11.17: An external attacker stole credentials and accessed a business system without authorization; the company blocked it right after detection. [Reported]
- 11.18: Reported to the relevant authorities as an intrusion incident. [Reported]
- 11.20: Announced the leak of 10,699 Kurly Curators (name, ID, phone number, email, social media info, some account numbers and resident registration or business registration numbers) and member ID numbers of 2 regular customers, and announced compensation of up to KRW 150,000. [Reported]
- 11.23: A full review additionally identified 199 current and former employees (name, department, email) and 2 customers (UUID, usage records). [Reported]

## 2. Attack Techniques

- An external attacker stole credentials and used them to access a business system without authorization. Which system and how the credentials were stolen were not disclosed. [Reported] ([Byline Network (바이라인네트워크), Kurly leaks personal data of 10,000-plus people… CEO Sophie Kim (김슬아): "up to KRW 150,000 compensation… full amount if harmed" (2026.11.20)](https://byline.network/2026/11/20_kurly-3/))
- After the leak was confirmed, access permissions to the documents were blocked. [Reported] ([Byline Network, Kurly leaks personal data of 10,000-plus people… CEO Sophie Kim: "up to KRW 150,000 compensation… full amount if harmed" (2026.11.20)](https://byline.network/2026/11/20_kurly-3/))

## 3. Prevention Checkpoints

- **Business system accounts:** Apply MFA and access location/device restrictions to internal collaboration and document systems, and revoke all sessions/tokens that may have been stolen.
- **Detection:** Detect logins from unusual IPs or times and bulk document viewing/downloads.
- **Reducing damage:** Remove settlement documents containing resident registration and account numbers from shared documents and narrow access to the responsible staff.

## References

- Byline Network, Kurly leaks personal data of 10,000-plus people… CEO Sophie Kim: "up to KRW 150,000 compensation… full amount if harmed" (2026.11.20): https://byline.network/2026/11/20_kurly-3/
- Byline Network, Kurly confirms 201 more personal data leak victims… including 199 current and former employees (2026.11.23): https://byline.network/?p=9004111222628764

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
