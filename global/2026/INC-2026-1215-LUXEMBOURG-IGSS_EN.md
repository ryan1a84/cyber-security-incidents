# [Incident Record] General Inspectorate of Social Security IGSS (government servers, Luxembourg)

> Summary: IGSS server, other administration servers and a technical server breached; whether data leaked is undisclosed. Internet-facing server entered via Microsoft flaw NemesIIS.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1215-LUXEMBOURG-IGSS |
| Target | General Inspectorate of Social Security IGSS (government servers, Luxembourg) |
| Category | Overseas |
| Occurred | 12.9 |
| Disclosed | 12.15 |
| Type | Vulnerability exploitation |
| Damage | IGSS server, other administration servers and a technical server breached; whether data leaked is undisclosed |
| Cause | Internet-facing server entered via Microsoft flaw NemesIIS |
| Impact Scale | Medium |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Patching |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2027-01-02 |

## 1. Incident Overview

- 12.9 evening: An internet-facing IGSS server was breached, the day after the patch came out. [Reported]
- 12.10 and 12.15: The crisis cell met, and the government disclosed it on 12.15. Affected servers were reinstalled. [Reported]

## 2. Attack Techniques

- The attacker entered the IGSS server through NemesIIS, then moved to other administration servers and a technical server on the state network. [Reported] ([Delano, Microsoft vulnerability compromises government servers (2026.12.15)](https://delano.lu/article/microsoft-vulnerability-compromises-government-servers))
- Where we looked: Delano.

## 3. Prevention Checkpoints

- **Emergency patching:** Apply patches for exploited flaws on exposed servers within 24 hours, or take them down.
- **Segmentation:** Block traffic from exposed servers to other agencies' servers by default.

## References

- Delano, Microsoft vulnerability compromises government servers (2026.12.15): https://delano.lu/article/microsoft-vulnerability-compromises-government-servers
- Delano, Cyberattacks: Luxembourg ends the year under pressure (2026.12.31): https://delano.lu/article/cyberattacks-luxembourg-ends-the-year-under-pressure

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
