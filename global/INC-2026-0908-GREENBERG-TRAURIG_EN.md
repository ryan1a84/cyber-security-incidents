# [Incident Record] Greenberg Traurig law firm (US)

> Summary: Some client documents of major US law firm Greenberg Traurig posted on the dark web. SSNs included; the company said its own systems were not breached.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0908-GREENBERG-TRAURIG |
| Target | Greenberg Traurig law firm (US) |
| Category | Overseas |
| Occurred | - |
| Disclosed | 9.8 |
| Type | Data leak |
| Damage | Some client documents posted on the dark web, including SSNs |
| Cause | Document access by an unauthorized actor; path undisclosed (breach of own systems denied) |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Greenberg Traurig is a major US law firm. The firm said an "unauthorized actor" accessed some documents and posted them on the dark web, and that it notified the small number of affected clients [Official]. Its filing with the Vermont Attorney General noted exposure of Social Security numbers (SSNs) [Reported].
- The firm said its own systems were not breached and operations were normal. It did not say where the documents leaked from [Official].

## 2. Attack Techniques

- The firm told Reuters that an unauthorized actor accessed a limited set of documents and posted them on the dark web. [Official] ([OODA Loop, Law firm Greenberg Traurig says limited data posted to dark web as cyber attacks mount (citing Reuters) (2026.9)](https://oodaloop.com/briefs/cyber/law-firm-greenberg-traurig-says-limited-data-posted-to-dark-web-as-cyber-attacks-mount/))
- A filing with the Vermont Attorney General the same week stated that SSN information was exposed. [Reported] ([OODA Loop, Law firm Greenberg Traurig says limited data posted to dark web as cyber attacks mount (citing Reuters) (2026.9)](https://oodaloop.com/briefs/cyber/law-firm-greenberg-traurig-says-limited-data-posted-to-dark-web-as-cyber-attacks-mount/))
- Since it said "the firm's systems were not breached," an external service or third party may have been the route, but the path has not been confirmed. [Inferred] ([OODA Loop, Law firm Greenberg Traurig says limited data posted to dark web as cyber attacks mount (citing Reuters) (2026.9)](https://oodaloop.com/briefs/cyber/law-firm-greenberg-traurig-says-limited-data-posted-to-dark-web-as-cyber-attacks-mount/))
- GRC Solutions classified it as a data theft and extortion incident disclosed on September 8. [Reported] ([GRC Solutions, Global data breaches and cyber attacks in September 2026 (2026.10)](https://grcsolutions.io/global-data-breaches-and-cyber-attacks-in-september-2026/))
- The intrusion method and vulnerability type are undisclosed. Where we looked: OODA Loop (citing Reuters), GRC Solutions and CM Alliance September roundups.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by building an inventory of where matter documents are copied outside the firm (collaboration sites, client shared folders, external vendors).
- **External sharing:** Check expiry and download logs of data rooms and file links shared with clients.

## References

- OODA Loop, Law firm Greenberg Traurig says limited data posted to dark web as cyber attacks mount (citing Reuters) (2026.9.11): https://oodaloop.com/briefs/cyber/law-firm-greenberg-traurig-says-limited-data-posted-to-dark-web-as-cyber-attacks-mount/
- GRC Solutions, Global data breaches and cyber attacks in September 2026 (2026.10): https://grcsolutions.io/global-data-breaches-and-cyber-attacks-in-september-2026/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
