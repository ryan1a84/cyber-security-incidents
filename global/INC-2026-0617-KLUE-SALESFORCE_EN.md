# [Incident Record] Salesforce Data Theft via Klue (LastPass, BeyondTrust, etc., Canada and USA)

> Summary: CRM and support data of 13+ companies leaked. OAuth tokens stolen using abandoned integration credentials.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0617-KLUE-SALESFORCE |
| Target | Salesforce Data Theft via Klue (LastPass, BeyondTrust, etc., Canada and USA) |
| Category | Overseas |
| Occurred | Unknown |
| Disclosed | 6.17 |
| Type | Supply chain |
| Damage | CRM and support data of 13+ companies leaked |
| Cause | OAuth tokens stolen using abandoned integration credentials |
| Impact Scale | Large |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Competitive intelligence SaaS Klue was breached, and CRM data was exfiltrated in bulk from customers' Salesforce instances connected to Klue [Reported].
- Many security companies, including LastPass, BeyondTrust, HackerOne and Recorded Future, confirmed impact [Official].
- It is a supply chain incident via SaaS integration tokens, like the 2025 Salesloft Drift incident [Inferred].

## 2. Attack Techniques

- On June 17, Salesforce issued a warning and the attack was reported the same day. [Reported] ([BleepingComputer, Klue OAuth breach linked to Icarus Salesforce data theft attacks (2026.6)](https://bleepingcomputer.com/news/security/klue-oauth-breach-linked-to-icarus-salesforce-data-theft-attacks))
- The attacker got in with credentials that Klue had created for a prototype integration and no longer used, but which were still live. [Reported] ([BleepingComputer, Klue OAuth breach linked to Icarus Salesforce data theft attacks (2026.6)](https://bleepingcomputer.com/news/security/klue-oauth-breach-linked-to-icarus-salesforce-data-theft-attacks))
- The attacker stole customers' OAuth tokens for the Battlecards integration from the Klue environment and queried the connected Salesforce instances directly. [Reported] ([BleepingComputer, Klue OAuth breach linked to Icarus Salesforce data theft attacks (2026.6)](https://bleepingcomputer.com/news/security/klue-oauth-breach-linked-to-icarus-salesforce-data-theft-attacks))
- Salesforce data was exported in bulk with automated scripts, and the customers notified that their own internal systems were not breached. [Reported] ([SecurityWeek, BeyondTrust, LastPass impacted by Klue Salesforce incident (2026.6)](https://www.securityweek.com/beyondtrust-lastpass-impacted-by-klue-salesforce-incident/amp/))
- 13 companies confirmed impact: LastPass, 8x8, Pendo, BeyondTrust, HackerOne, Huntress, Insurity, Jamf, OneTrust, Recorded Future, Snyk, Sprout Social and Tanium. [Official] ([SecurityWeek, BeyondTrust, LastPass impacted by Klue Salesforce incident (2026.6)](https://www.securityweek.com/beyondtrust-lastpass-impacted-by-klue-salesforce-incident/amp/))
- It was reported to be the work of new extortion group 'Icarus' and unrelated to ShinyHunters. [Reported] ([BleepingComputer, Klue OAuth breach linked to Icarus Salesforce data theft attacks (2026.6)](https://bleepingcomputer.com/news/security/klue-oauth-breach-linked-to-icarus-salesforce-data-theft-attacks))

## 3. Prevention Checkpoints

- **Integration credentials:** Inventory integration accounts and tokens created for prototypes and PoCs, and revoke them as soon as they are unused.
- **Connected apps:** Minimize Salesforce Connected App permissions and apply IP restrictions and token lifetimes.
- **Bulk export:** Alert on bulk queries and Bulk API calls by integration app accounts.

## References

- BleepingComputer, Klue OAuth breach linked to Icarus Salesforce data theft attacks (2026.6.18): https://bleepingcomputer.com/news/security/klue-oauth-breach-linked-to-icarus-salesforce-data-theft-attacks
- SecurityWeek, BeyondTrust, LastPass impacted by Klue Salesforce incident (2026.6.24): https://www.securityweek.com/beyondtrust-lastpass-impacted-by-klue-salesforce-incident/amp/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
