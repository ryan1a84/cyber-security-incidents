# [Incident Record] UserWay (web accessibility widget, USA)

> Summary: Checkouts of 10 or more stores using the widget targeted, card losses undisclosed. Widget script on its own CDN altered, how is undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1217-USERWAY-WIDGET |
| Target | UserWay (web accessibility widget, USA) |
| Category | Overseas |
| Occurred | 12.17 |
| Disclosed | 12.17 |
| Type | Supply chain |
| Damage | Checkouts of 10 or more stores using the widget targeted, card losses undisclosed |
| Cause | Widget script on its own CDN altered, how is undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Distribution integrity |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- On December 17 the widget.js file served from the CDN of accessibility vendor UserWay was altered, so sites with the widget loaded card-skimming code. It was changed at 03:37 UTC and restored at 14:34 UTC. [Reported]
- The attacker targeted ten online stores, and later builds listed up to sixteen. The number of customers whose card data was stolen is unknown, and the source reports no company statement. [Reported]

## 2. Attack Techniques

- Code was appended after the intact original content, loading a script from a separate S3 bucket named to look like UserWay's. [Reported] ([Report URI, Magecart Supply Chain Attack: UserWay Accessibility Widget Compromised (2026.12)](https://blog.report-uri.com/magecart-supply-chain-attack-userway-accessibility-widget-compromised/))
- The loader contacted a control server that picked target stores and sent a tailored skimmer, and stolen data was encrypted and sent out over WebRTC. [Reported] ([Report URI, Magecart Supply Chain Attack: UserWay Accessibility Widget Compromised (2026.12)](https://blog.report-uri.com/magecart-supply-chain-attack-userway-accessibility-widget-compromised/))
- Report URI ties the same operator to the Lowe's checkout skimmer two days earlier. How UserWay was breached is undisclosed. [Reported] ([Report URI, Magecart Supply Chain Attack: UserWay Accessibility Widget Compromised (2026.12)](https://blog.report-uri.com/magecart-supply-chain-attack-userway-accessibility-widget-compromised/))
- Where we looked: Report URI (no UserWay statement found).

## 3. Prevention Checkpoints

- **Remove widgets from checkout:** Take accessibility, chat and analytics widgets off checkout pages, or place them in a sandboxed iframe if required.
- **Pin and hash:** Load outside scripts only from version-pinned URLs with SRI hashes so changed files do not run.
- **Vendor release monitoring:** Widget vendors should roll back CDN files changed outside the release process at once and notify customers.

## References

- Report URI, Magecart Supply Chain Attack: UserWay Accessibility Widget Compromised (2026.12.17): https://blog.report-uri.com/magecart-supply-chain-attack-userway-accessibility-widget-compromised/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
