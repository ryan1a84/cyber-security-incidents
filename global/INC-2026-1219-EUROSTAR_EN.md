# [Incident Record] Eurostar (international high-speed rail, UK/France)

> Summary: Names, emails and December trip details, some birth dates. Breach of an outside vendor app used by operations staff, path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1219-EUROSTAR |
| Target | Eurostar (international high-speed rail, UK/France) |
| Category | Overseas |
| Occurred | 12.17 detected |
| Disclosed | 12.19 |
| Type | Data leak |
| Damage | Names, emails and December trip details, some birth dates |
| Cause | Breach of an outside vendor app used by operations staff, path undisclosed |
| Impact Scale | Medium |
| Attack Cost | Medium (inferred) |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- Eurostar detected unauthorized activity on Dec 17 in an outside vendor app its operations teams use, and disclosed it in a press release on Dec 19. [Reported]
- Names, emails and December trips (dates, routes, booking references, seats) may be exposed; some records also hold phone numbers, birth dates and assistance requests. [Reported]
- The company says payment, passport and password data were not affected; it has not named the vendor or the number of people. [Reported]

## 2. Attack Techniques

- Attackers reached customer data through an app supplied by an outside vendor, not Eurostar's own systems. [Reported] ([BleepingComputer, European railway operator Eurostar discloses data breach (2026.12)](https://www.bleepingcomputer.com/news/security/european-railway-operator-eurostar-discloses-data-breach/))
- The intrusion method and vulnerability type are undisclosed. [Reported] ([BleepingComputer, European railway operator Eurostar discloses data breach (2026.12)](https://www.bleepingcomputer.com/news/security/european-railway-operator-eurostar-discloses-data-breach/))
- Where we looked: BleepingComputer, The Record.

## 3. Prevention Checkpoints

- **Minimize vendor data:** Send vendors only the customer fields the job needs, and get proof of deletion once it is done.
- **Vendor access control:** Split query rights in vendor systems by task and require by contract that bulk downloads also alert you.
- **Follow-up scams:** Leaked booking or order details feed impersonation, so tell customers first that you never ask for payment outside the official app.

## References

- BleepingComputer, European railway operator Eurostar discloses data breach (2026.12.21): https://www.bleepingcomputer.com/news/security/european-railway-operator-eurostar-discloses-data-breach/
- The Record, Eurostar cyberattack report (2026.12.21): https://therecord.media/eurostar-cyberattack-europe-trains

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
