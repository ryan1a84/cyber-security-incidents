# [Incident Record] Bell Canada (Canada)

> Summary: Enterprise customer contact details, ticket information, some equipment IPs. Access to the pre-production environment of the line ordering system (Maximo); path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1120-BELL-CANADA |
| Target | Bell Canada (Canada) |
| Category | Overseas |
| Occurred | 11.17 |
| Disclosed | 11.20 |
| Type | Data leak |
| Damage | Enterprise customer contact details, ticket information, some equipment IPs |
| Cause | Access to the pre-production environment of the line ordering system (Maximo); path undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Assets/data (inferred) |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Canadian telecom Bell notified enterprise customers that the pre-production environment of its Maximo system for line ordering and provisioning had been breached [Official].
- The company called the attacker an "agentic attacker" but did not explain what that meant or who was behind it [Official].

## 2. Attack Techniques

- On November 17 an unauthorized party entered the Maximo pre-production environment used for line ordering and provisioning. [Official] ([BleepingComputer, Bell Canada says 'agentic' hacker stole enterprise customer data (2026.11)](https://www.bleepingcomputer.com/news/security/bell-canada-says-agentic-hacker-stole-enterprise-customer-data/))
- The exfiltrated data was enterprise customer contacts' names, titles, emails and phone numbers, ticket titles, and some network equipment IPs. The company said no credentials or attachments were included. [Official] ([BleepingComputer, Bell Canada says 'agentic' hacker stole enterprise customer data (2026.11)](https://www.bleepingcomputer.com/news/security/bell-canada-says-agentic-hacker-stole-enterprise-customer-data/))
- Since real customer data was present in the pre-production environment, we judged that test environment data management had broken down. [Inferred]
- The intrusion method and vulnerability type are undisclosed. Where we looked: BleepingComputer, security media search. [Reported] ([BleepingComputer, Bell Canada says 'agentic' hacker stole enterprise customer data (2026.11)](https://www.bleepingcomputer.com/news/security/bell-canada-says-agentic-hacker-stole-enterprise-customer-data/))

## 3. Prevention Checkpoints

- **Pre-production environments:** Use pseudonymized data instead of real data in test and pre-production environments. (based on inferred path)
- **External exposure:** Manage external access paths and accounts for pre-production environments to the same standard as production.
- **Impersonation preparedness:** Work with customers to watch for vendor-impersonation requests using the leaked contact information.

## References

- BleepingComputer, Bell Canada says 'agentic' hacker stole enterprise customer data (2026.11.20): https://www.bleepingcomputer.com/news/security/bell-canada-says-agentic-hacker-stole-enterprise-customer-data/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
