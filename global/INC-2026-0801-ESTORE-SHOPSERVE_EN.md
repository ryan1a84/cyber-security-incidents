# [Incident Record] E-Store (Eストアー) (online store builder SaaS Shopserve, Japan)

> Summary: Up to 8.85 million records of buyer data from Shopserve-hosted stores. Unauthorized access to Shopserve servers and execution of a malicious program.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0801-ESTORE-SHOPSERVE |
| Target | E-Store (Eストアー) (online store builder SaaS Shopserve, Japan) |
| Category | Overseas |
| Occurred | 8.1 |
| Disclosed | 8.1 |
| Type | Supply chain |
| Damage | Up to 8.85 million records of buyer data from Shopserve-hosted stores |
| Cause | Unauthorized access to Shopserve servers and execution of a malicious program |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- An external attacker ran a program on servers of Shopserve (ショップサーブ), an online store building and operation SaaS, and sent buyer data from hosted stores outside [Official]. Several stores relying on the one platform (デザインフィル (Designphil), マルキユー (Marukyu), etc.) separately announced the same incident [Reported].

## 2. Attack Techniques

- Between 9:09 and 11:06 on August 1, an external attacker ran an unauthorized program on Shopserve servers and transmitted buyer data externally. [Official] ([E-Store, Apology and notice regarding personal data leak due to unauthorized access (2026.08)](https://estore.jp/press/20260801/))
- Up to 8,853,839 records (including duplicates) were affected, including entered data such as name, address, phone, email and workplace; whether cardholder names and partial card numbers were included was under investigation. [Official] ([E-Store, Apology and notice regarding personal data leak due to unauthorized access (2026.08)](https://estore.jp/press/20260801/))
- Stores using Shopserve, such as Designphil and Marukyu, each issued notices in August citing the same unauthorized server access. [Reported] ([Unitis, August 2026 security incident news roundup (2026)](https://unitis.jp/articles/24442/))
- The intrusion method and vulnerability type are undisclosed.
- Where we looked: E-Store 8.1 notice, Unitis August incident roundup.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by reviewing executable paths (upload and admin functions) and admin privileges on SaaS servers where multiple customers' data converges.
- **Hosted stores:** Reduce the retention period and items of buyer data left with the platform, and set notice and notification procedures for platform incidents in advance.

## References

- E-Store, Apology and notice regarding personal data leak due to unauthorized access (2026.08.01): https://estore.jp/press/20260801/
- Unitis, August 2026 security incident news roundup (2026): https://unitis.jp/articles/24442/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
