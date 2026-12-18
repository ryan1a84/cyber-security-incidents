# [Incident Record] 'City-Forum' Salesforce/ServiceNow guest portal data theft campaign (multiple countries)

> Summary: Unauthenticated collection of telecom, finance, software and public-sector portal data. Abuse of excessive guest (unauthenticated) user permissions.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0812-CITY-FORUM |
| Target | 'City-Forum' Salesforce/ServiceNow guest portal data theft campaign (multiple countries) |
| Category | Overseas |
| Occurred | 2025.3– |
| Disclosed | 8.12 |
| Type | Data leak |
| Damage | Unauthenticated collection of telecom, finance, software and public-sector portal data |
| Cause | Abuse of excessive guest (unauthenticated) user permissions |
| Impact Scale | Medium |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization |
| ATT&CK Initial Access | T1190 (inferred) |
| Evidence | [Overseas (Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Security firm Reco disclosed the 'City-Forum' campaign, which scrapes data by abusing guest (unauthenticated) access to Salesforce Experience Cloud and ServiceNow portals [Reported]. It was not a breach of the platforms themselves; data that customers had left open to anonymous users was taken. The number of victims has not been disclosed.

## 2. Attack Techniques

- The campaign abused unauthenticated guest access to Salesforce Aura and LWR sites, and it was said to be the first case of LWR's UI-API guest path being used in a real attack. [Reported] ([SecurityWeek, Stealthy 'City-Forum' Attacks Target Salesforce and ServiceNow With Custom Toolset (2026.08)](https://www.securityweek.com/stealthy-city-forum-attacks-target-salesforce-and-servicenow-with-custom-toolset/))
- The attacker used a single custom tool written in Go to sweep ServiceNow service portal search endpoints and LWR GraphQL to extract data. [Reported] ([SecurityWeek, Stealthy 'City-Forum' Attacks Target Salesforce and ServiceNow With Custom Toolset (2026.08)](https://www.securityweek.com/stealthy-city-forum-attacks-target-salesforce-and-servicenow-with-custom-toolset/))
- Scanning came from a single IP, unchanged since March 2025, and over 560,000 events were recorded at the most heavily hit target. [Reported] ([SecurityWeek, Stealthy 'City-Forum' Attacks Target Salesforce and ServiceNow With Custom Toolset (2026.08)](https://www.securityweek.com/stealthy-city-forum-attacks-target-salesforce-and-servicenow-with-custom-toolset/))
- Targets are believed to be telecom, finance, software companies and public-sector portals, and where self-registration is enabled the attacker could also switch to an authenticated user. [Reported] ([SecurityWeek, Stealthy 'City-Forum' Attacks Target Salesforce and ServiceNow With Custom Toolset (2026.08)](https://www.securityweek.com/stealthy-city-forum-attacks-target-salesforce-and-servicenow-with-custom-toolset/))

## 3. Prevention Checkpoints

- **Guest permissions:** Review all guest user object/field permissions and search exposure in Experience Cloud and ServiceNow portals and close them.
- **Detection:** Alert per IP on bulk Aura, GraphQL and search API calls from guest sessions.
- **Self-registration:** Turn off portal self-registration that is not in use.

## References

- SecurityWeek, Stealthy 'City-Forum' Attacks Target Salesforce and ServiceNow With Custom Toolset (2026.08.12): https://www.securityweek.com/stealthy-city-forum-attacks-target-salesforce-and-servicenow-with-custom-toolset/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
