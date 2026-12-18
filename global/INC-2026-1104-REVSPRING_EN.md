# [Incident Record] RevSpring (USA)

> Summary: Information (including SSNs) of patients using hospital online bill payment; number of people unconfirmed. Unauthorized access to an internal support tool for hospital billing; method undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1104-REVSPRING |
| Target | RevSpring (USA) |
| Category | Overseas |
| Occurred | 5.15–6.1 |
| Disclosed | 11.4 |
| Type | Data leak |
| Damage | Information (including SSNs) of patients using hospital online bill payment; number of people unconfirmed |
| Cause | Unauthorized access to an internal support tool for hospital billing; method undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Hospital billing service provider RevSpring reported that information on patients using online bill payment was leaked through unauthorized access to an internal support tool [Official].
- Leaked items are names, addresses, emails, phone numbers, dates of birth and SSNs; it said medical and financial information was not affected [Reported]. The number of people could not be officially confirmed (secondary sources: about 1.97 million to 2.23 million people).

## 2. Attack Techniques

- For about two weeks from May 15 to June 1, an unidentified third party accessed the internal support tool. [Reported] ([UpGuard, RevSpring data breach exposes Social Security numbers and patient information (2026.11)](https://www.upguard.com/news/revspring-data-breach-2026-11-04))
- The intrusion method and vulnerability type are undisclosed. Where we looked: UpGuard (citing the California Attorney General filing), security media search. [Reported] ([UpGuard, RevSpring data breach exposes Social Security numbers and patient information (2026.11)](https://www.upguard.com/news/revspring-data-breach-2026-11-04))

## 3. Prevention Checkpoints

- **Cause undisclosed:** Reduce the accounts and functions in customer support tools that can bulk-query patient information.
- **Client hospitals:** Remove items not needed for billing, such as SSNs, from patient information passed to billing service providers.

## References

- UpGuard, RevSpring data breach exposes Social Security numbers and patient information (2026.11): https://www.upguard.com/news/revspring-data-breach-2026-11-04

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
