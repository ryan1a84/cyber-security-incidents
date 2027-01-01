# [Incident Record] UN World Food Programme (WFP) Gaza self-registration app (Palestine)

> Summary: Names, ID numbers and locations of about 600,000 aid-recipient households leaked. Path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0531-WFP-GAZA |
| Target | UN World Food Programme (WFP) Gaza self-registration app (Palestine) |
| Category | Overseas |
| Occurred | 5.14 |
| Disclosed | 5.31 |
| Type | Data leak |
| Damage | Names, ID numbers and contact details of about 600,000 households in the Gaza Strip |
| Cause | Intrusion path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- On May 31 (Sun), WFP announced via its Gaza Telegram channel a breach of the aid-recipient self-registration app (SRA) [Official]. The registration platform was halted to reinforce security [Official].

## 2. Attack Techniques

- WFP said the attacker intruded into the system on May 14. [Official] ([BleepingComputer, UN World Food Programme breach affects 600,000 Gaza households (2026.06.04)](https://www.bleepingcomputer.com/news/security/un-world-food-programme-breach-affects-600-000-gaza-households/))
- Names, ID numbers, phone numbers and neighborhood-level location data of about 600,000 households were leaked. [Official] ([BleepingComputer, UN World Food Programme breach affects 600,000 Gaza households (2026.06.04)](https://www.bleepingcomputer.com/news/security/un-world-food-programme-breach-affects-600-000-gaza-households/))
- The registration platform was suspended for urgent security measures, and aid distribution was said to continue. [Official] ([BleepingComputer, UN World Food Programme breach affects 600,000 Gaza households (2026.06.04)](https://www.bleepingcomputer.com/news/security/un-world-food-programme-breach-affects-600-000-gaza-households/))
- The intrusion method and vulnerability type are undisclosed.
- Where we looked: BleepingComputer (citing the WFP Telegram notice and The New Humanitarian), Privacy Guides weekly roundup.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by reviewing authentication and lookup APIs and admin accounts of the internet-facing registration app.
- **Vulnerable-population data:** Store location and identity data separately once the registration purpose is complete, and minimize lookups.

## References

- BleepingComputer, UN World Food Programme breach affects 600,000 Gaza households (2026.06.04): https://www.bleepingcomputer.com/news/security/un-world-food-programme-breach-affects-600-000-gaza-households/
- Privacy Guides, Data Breach Roundup (May 29 - June 4, 2026) (2026.06.05): https://www.privacyguides.org/news/2026/06/05/data-breach-roundup-may-29-june-4-2026/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
