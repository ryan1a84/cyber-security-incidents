# [Incident Record] Lawson (convenience stores, Japan)

> Summary: Leak of 2.15 million Lawson ID records confirmed. 26 partial card numbers from the app reservation system. Path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1008-LAWSON |
| Target | Lawson (convenience stores, Japan) |
| Category | Overseas |
| Occurred |  |
| Disclosed | 10.8 |
| Type | Data leak |
| Damage | 2.15 million Lawson ID records; partial card numbers in 26 app reservations |
| Cause | Unauthorized access to Lawson ID and app reservation systems; path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Lawson disclosed unauthorized access to its member authentication service "Lawson ID" and its "Lawson App Reservation" system [Official].
- Emails and names (and, depending on registration, gender, phone numbers and addresses) in 2,155,345 Lawson ID records were confirmed leaked [Official].
- From the app reservation system, names, phone numbers and partial card numbers in 26 records leaked [Official].

## 2. Attack Techniques

- The intrusion method and vulnerability type are undisclosed.
- The company said it blocked suspicious access sources and is contacting victims, and did not disclose the intrusion method. [Reported] ([Impress Watch, Data leaks that won't stop: Lawson, Skyticket, Daiichikosho and more (2026.10.9)](https://www.watch.impress.co.jp/docs/news/2147072.html))
- Where we looked: Impress Watch report summarizing Lawson's announcement.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by reviewing API permissions and query scopes of the integrated member authentication (ID) service and linked apps.
- **Bulk queries:** Limit bulk member data queries per source and tie anomalous queries to real-time alerts.

## References

- Impress Watch, Data leaks that won't stop: Lawson, Skyticket, Daiichikosho and more (2026.10.9): https://www.watch.impress.co.jp/docs/news/2147072.html

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
