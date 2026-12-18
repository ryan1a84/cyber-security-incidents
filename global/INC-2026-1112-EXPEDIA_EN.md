# [Incident Record] Expedia (US)

> Summary: Company has not disclosed scale (N0n claims hundreds of millions of records). Via a third-party data platform vendor. Analysts point to a stolen vendor key (Qubole).

| Field | Value |
|---|---|
| Incident ID | INC-2026-1112-EXPEDIA |
| Target | Expedia (US) |
| Category | Overseas |
| Occurred | Undisclosed |
| Disclosed | 11.12 |
| Type | Supply chain |
| Damage | Company has not disclosed scale (N0n claims hundreds of millions of records) |
| Cause | Via a third-party data platform vendor. Analysts point to a stolen vendor key (Qubole) |
| Impact Scale | Small |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Expedia confirmed that the attacker entered its systems via a compromised third-party data platform vendor [Official]. It said other companies were also affected by the same attack.
- N0n claims nearly 1 billion records, including 830 million loyalty records, but the company has not confirmed the figures [Claimed].

## 2. Attack Techniques

- On November 12, Expedia confirmed to Skift that the attacker entered via a compromised third-party data platform vendor. [Official] ([Security Affairs, Extortion Group Claims Theft of Nearly One Billion Expedia Traveler Records (2026.11)](https://securityaffairs.com/203062/cyber-crime/extortion-group-claims-theft-of-nearly-one-billion-expedia-traveler-records.html))
- Wiz and Sentra analyzed that a stolen Qubole vendor key became a trusted path into Expedia's big data platform. [Reported] ([Security Affairs, Extortion Group Claims Theft of Nearly One Billion Expedia Traveler Records (2026.11)](https://securityaffairs.com/203062/cyber-crime/extortion-group-claims-theft-of-nearly-one-billion-expedia-traveler-records.html))
- N0n claims it also took production credentials and source code through this path. [Claimed] ([Security Affairs, Extortion Group Claims Theft of Nearly One Billion Expedia Traveler Records (2026.11)](https://securityaffairs.com/203062/cyber-crime/extortion-group-claims-theft-of-nearly-one-billion-expedia-traveler-records.html))

## 3. Prevention Checkpoints

- **Vendor keys:** Find and revoke vendor keys and integration accounts whose contracts have ended or that are unused.
- **Big data platform:** Set rules to detect bulk lookups and exfiltration coming in via external vendor keys.
- **Downstream/chain impact:** Notify affiliates and customers using the same vendor to rotate keys all at once.

## References

- Security Affairs, Extortion Group Claims Theft of Nearly One Billion Expedia Traveler Records (2026.11.14): https://securityaffairs.com/203062/cyber-crime/extortion-group-claims-theft-of-nearly-one-billion-expedia-traveler-records.html

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
