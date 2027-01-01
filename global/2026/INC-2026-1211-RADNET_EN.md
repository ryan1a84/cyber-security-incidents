# [Incident Record] RadNet (US)

> Summary: 3 incidents from October to December, disruption to operations at some centers. Exploitation of a vulnerability in old eRAD software, among others.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1211-RADNET |
| Target | RadNet (US) |
| Category | Overseas |
| Occurred | October, November, December (3 incidents) |
| Disclosed | 12.11 |
| Type | Service outage |
| Damage | 3 incidents from October to December, disruption to operations at some centers |
| Cause | Exploitation of a vulnerability in old eRAD software, among others |
| Impact Scale | Large |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Patching |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- US radiology chain RadNet disclosed 3 cyber incidents from October, November and December together in an 8-K [Official].
- In the December incident, care and workflows were disrupted for some DeepHealth customers and RadNet-owned centers [Official]. Possible exposure of patient data is also being checked.

## 2. Attack Techniques

- The October incident involved exploiting a vulnerability in old eRAD software to access the data of one DeepHealth customer. [Official] ([SEC EDGAR, RadNet Form 8-K (3 cybersecurity incidents) (2026.12)](https://www.sec.gov/Archives/edgar/data/790526/000168316826009451/radnet_8k.htm))
- The November incident occurred on a third-party integration server for eRAD on-premises data integration; the server was isolated and potentially exposed credentials were suspended. The intrusion method was not disclosed. [Official] ([SEC EDGAR, RadNet Form 8-K (3 cybersecurity incidents) (2026.12)](https://www.sec.gov/Archives/edgar/data/790526/000168316826009451/radnet_8k.htm))
- The December incident occurred in the DeepHealth cloud environment, and some services were taken down during isolation. The intrusion path is undisclosed. [Official] ([SEC EDGAR, RadNet Form 8-K (3 cybersecurity incidents) (2026.12)](https://www.sec.gov/Archives/edgar/data/790526/000168316826009451/radnet_8k.htm))
- The company said AI-based intrusion attempts have recently been increasing, but did not say whether AI was used in the three incidents. [Official] ([SEC EDGAR, RadNet Form 8-K (3 cybersecurity incidents) (2026.12)](https://www.sec.gov/Archives/edgar/data/790526/000168316826009451/radnet_8k.htm))

## 3. Prevention Checkpoints

- **Old medical software:** Build a list of old eRAD versions installed at client sites and enforce security patch application.
- **Integration servers:** Restrict on-premises integration server accounts to least privilege and detect anomalous queries.
- **Isolation procedure:** Prepare alternative paths in advance so care workflows are not cut off when the cloud environment is isolated.

## References

- SEC EDGAR, RadNet Form 8-K (3 cybersecurity incidents) (2026.12.11): https://www.sec.gov/Archives/edgar/data/790526/000168316826009451/radnet_8k.htm

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5 · Appendix C
