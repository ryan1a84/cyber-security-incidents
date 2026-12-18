# [Incident Record] Endesa / Energía XXI (Spain)

> Summary: Customers' national ID numbers (DNI), IBANs, etc. leaked. Commercial platform accessed with a compromised internal account.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0112-ENDESA |
| Target | Endesa / Energía XXI (Spain) |
| Category | Overseas |
| Occurred | - |
| Disclosed | 1.12 |
| Type | Data leak |
| Damage | Contract customers' DNI, IBAN, etc. leaked (20 million records claimed for sale) |
| Cause | Unauthorized access to commercial platform with a compromised internal account |
| Impact Scale | Large |
| Attack Cost | Medium (inferred) |
| Initial Access Path (attacker view) | Use of accounts/keys (inferred) |
| Failed Control (practitioner view) | Accounts/keys/sessions (inferred) |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Endesa, Spain's largest power company, and its affiliated retailer Energía XXI notified customers that personal data of energy contract customers leaked through unauthorized access to a commercial platform [Official]. The attacker put it up for sale, claiming 20 million records [Claimed].

## 2. Attack Techniques

- It detected abnormal and illegitimate access on the commercial platform, blocked access by the compromised internal account and analyzed logs. [Official] ([BleepingComputer, Spanish energy giant Endesa discloses data breach affecting customers (2026.1)](https://www.bleepingcomputer.com/news/security/spanish-energy-giant-endesa-discloses-data-breach-affecting-customers/))
- It said leaked items were identity, contact details, national ID number (DNI), contract information and payment information such as IBAN, and that passwords were not included. [Official] ([BleepingComputer, Spanish energy giant Endesa discloses data breach affecting customers (2026.1)](https://www.bleepingcomputer.com/news/security/spanish-energy-giant-endesa-discloses-data-breach-affecting-customers/))
- The attacker claimed about 20 million records (about 1TB of SQL), posted samples and said it would sell to a single buyer. [Claimed] ([BleepingComputer, Spanish energy giant Endesa discloses data breach affecting customers (2026.1)](https://www.bleepingcomputer.com/news/security/spanish-energy-giant-endesa-discloses-data-breach-affecting-customers/))
- How the internal account was compromised was not disclosed. [Reported] ([BleepingComputer, Spanish energy giant Endesa discloses data breach affecting customers (2026.1)](https://www.bleepingcomputer.com/news/security/spanish-energy-giant-endesa-discloses-data-breach-affecting-customers/))

## 3. Prevention Checkpoints

- **Internal account authentication:** Apply MFA and restrict access locations for business platform accounts that reach the customer DB. (based on inferred path)
- **Bulk lookup detection:** Catch bulk lookups and exports by a single account in real time.
- **Separating sensitive items:** Encrypt DNI and IBAN separately and mask them on lookup screens.

## References

- BleepingComputer, Spanish energy giant Endesa discloses data breach affecting customers (2026.1): https://www.bleepingcomputer.com/news/security/spanish-energy-giant-endesa-discloses-data-breach-affecting-customers/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
