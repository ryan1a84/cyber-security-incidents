# [Incident Record] bpost (postal operator, Sign4Me registered mail, Belgium)

> Summary: ID card data of 292,000 people, about 100,000 business contacts. Breach of the Sign4Me service database, path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1222-BPOST-SIGN4ME |
| Target | bpost (postal operator, Sign4Me registered mail, Belgium) |
| Category | Overseas |
| Occurred | 12.18 detected |
| Disclosed | 12.22 |
| Type | Data leak |
| Damage | ID card data of 292,000 people, about 100,000 business contacts |
| Cause | Breach of the Sign4Me service database, path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- Belgian postal operator bpost found an attack on Dec 18 and confirmed on Dec 22 that ID card data of 292,000 users of its Sign4Me registered mail service were stolen. [Reported]
- About 100,000 business contacts (names, work emails, work addresses) also left a separate B2B database. [Reported]
- Users who authenticated through the itsme app are not affected. The national cyber centre, regulator and federal police were notified. [Reported]

## 2. Attack Techniques

- The intrusion method and vulnerability type are undisclosed. [Reported] ([Dutch IT Channel, bpost: data van 292.000 klanten gestolen bij cyberaanval (2026.12)](https://www.dutchitchannel.nl/news/768230/bpost-data-van-292-000-klanten-gestolen-bij-cyberaanval))
- Where we looked: Dutch IT Channel.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Until the path is known, start with alerts on bulk queries and downloads from customer databases and reissue of external accounts and sessions.
- **ID data retention:** Delete ID numbers and copies once checked; if they must stay, encrypt them apart from other customer data.
- **Use external eID:** Accept only the verification result from an eID app instead of reading and storing ID cards yourself.

## References

- Dutch IT Channel, bpost: data van 292.000 klanten gestolen bij cyberaanval (2026.12.24): https://www.dutchitchannel.nl/news/768230/bpost-data-van-292-000-klanten-gestolen-bij-cyberaanval

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
