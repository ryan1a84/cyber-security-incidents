# [Incident Record] Allstate (property insurance, USA)

> Summary: Nationwide customer and agent system outages from Nov 23, data impact under investigation. Attack believed to be AI-driven, services cut by containment.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1215-ALLSTATE |
| Target | Allstate (property insurance, USA) |
| Category | Overseas |
| Occurred | 11.18 detected |
| Disclosed | 12.15 |
| Type | Service outage |
| Damage | Nationwide customer and agent system outages from Nov 23, data impact under investigation |
| Cause | Attack believed to be AI-driven, services cut by containment |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Availability |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- Allstate detected suspicious activity on November 18, and from November 23 customer service, agent support and new policy sales were disrupted nationwide. On December 15 it first attributed the outage to cyberattacks in a filing. [Reported]
- Services were largely restored in early December, though agents still reported problems. The company has not said whether data was compromised. [Reported]

## 2. Attack Techniques

- The company believes the activity was AI-driven but has not explained what role AI played. [Official] ([미국 증권거래위원회, Allstate Corp Form 8-K (2026.12)](https://www.sec.gov/Archives/edgar/data/899051/000089905126000166/all-20261215.htm))
- The disruption came from containment measures taken to stop the attack. [Official] ([미국 증권거래위원회, Allstate Corp Form 8-K (2026.12)](https://www.sec.gov/Archives/edgar/data/899051/000089905126000166/all-20261215.htm))
- The intrusion method and vulnerability type are undisclosed. [Official] ([미국 증권거래위원회, Allstate Corp Form 8-K (2026.12)](https://www.sec.gov/Archives/edgar/data/899051/000089905126000166/all-20261215.htm))
- Where we looked: Allstate filing, SecurityWeek, TechCrunch, Help Net Security.

## 3. Prevention Checkpoints

- **Cause undisclosed:** The path is not public, so review business continuity after containment first.
- **Segmented shutdown:** Segment quoting, payment and email systems so an affected zone can be cut without taking everything down.
- **Fallback intake:** Rehearse fallback procedures for claims intake and payments during a multi-week outage.

## References

- 미국 증권거래위원회, Allstate Corp Form 8-K (2026.12.15): https://www.sec.gov/Archives/edgar/data/899051/000089905126000166/all-20261215.htm
- SecurityWeek, Cyberattack Wave Hits US Insurers as MetLife, Athene, Allstate Disclose Incidents (2026.12.16): https://www.securityweek.com/cyberattack-wave-hits-us-insurers-as-metlife-athene-allstate-come-forward/
- TechCrunch, Allstate finally admits massive tech outage was caused by AI-driven cyberattacks (2026.12.15): https://techcrunch.com/2026/12/15/allstate-finally-admits-massive-tech-outage-was-caused-by-ai-driven-cyberattacks/
- Help Net Security, Allstate blames AI-driven cyberattacks for widespread system outages (2026.12.16): https://www.helpnetsecurity.com/2026/12/16/allstate-ai-driven-cyberattacks-outage/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
