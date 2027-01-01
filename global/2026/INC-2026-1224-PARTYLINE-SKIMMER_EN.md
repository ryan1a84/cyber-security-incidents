# [Incident Record] PartyLine payment-page card skimming (eight countries)

> Summary: Skimmer loaders on 300+ payment pages in eight countries. Tampered shared checkout scripts, skimmer sent over WebRTC.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1224-PARTYLINE-SKIMMER |
| Target | PartyLine payment-page card skimming (eight countries) |
| Category | Overseas |
| Occurred | 2026.11 to 12 |
| Disclosed | 12.24 |
| Type | Supply chain |
| Damage | Skimmer loaders on 300+ payment pages in eight countries |
| Cause | Tampered shared checkout scripts, skimmer sent over WebRTC |
| Impact Scale | Large |
| Attack Cost | Medium (inferred) |
| Initial Access Path (attacker view) | Via vendor/cloud (inferred) |
| Failed Control (practitioner view) | Distribution integrity |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- Guardio Labs found card-stealing loaders on more than 300 payment pages in eight countries and named the operation PartyLine. They include portals for parking fines, utilities, property tax and Social Security, and a platform behind over 220 furniture stores. [Reported]
- In November, a shared checkout form hosted by payment processor Payway was modified, spreading the skimmer to about 80 US newspaper sites. The number of stolen cards is undisclosed. [Reported]

## 2. Attack Techniques

- A loader hosted on GitHub is served through jsDelivr, and the skimmer itself arrives over a WebRTC data channel. It never appears as a web request, so it evades CSP and traffic tools. [Reported] ([The Hacker News, Hackers Plant Card-Skimming Loaders on 300+ Payment Pages, Including Tax and Social Security Portals (2026.12)](https://thehackernews.com/2026/12/hackers-plant-card-skimming-loaders-on.html))
- It waits for card fields to appear, then captures card number, expiry, CVV and, when requested, name, contact details and address. [Reported] ([The Hacker News, Hackers Plant Card-Skimming Loaders on 300+ Payment Pages, Including Tax and Social Security Portals (2026.12)](https://thehackernews.com/2026/12/hackers-plant-card-skimming-loaders-on.html))
- Where we looked: The Hacker News, reports citing Guardio Labs and Sansec.

## 3. Prevention Checkpoints

- **Treat WebRTC on checkout as an incident:** Block or alert on RTCPeerConnection on checkout pages, which have no reason to use it.
- **Pin third-party scripts:** Pin versions and SRI hashes for CDN scripts and avoid allowing whole CDNs in CSP.

## References

- The Hacker News, Hackers Plant Card-Skimming Loaders on 300+ Payment Pages, Including Tax and Social Security Portals (2026.12.24): https://thehackernews.com/2026/12/hackers-plant-card-skimming-loaders-on.html

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
