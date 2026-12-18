# [Incident Record] UNC6671 help desk voice phishing campaign (Point72 and other Wall Street hedge funds, USA)

> Summary: SSO accounts stolen via calls impersonating the IT help desk, then cloud data stolen. Wall Street hedge funds targeted.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0806-HEDGEFUND-VISHING |
| Target | UNC6671 help desk voice phishing campaign (Point72 and other Wall Street hedge funds, USA) |
| Category | Overseas |
| Occurred |  |
| Disclosed | 8.6 |
| Type | Account takeover |
| Damage | Attack on Point72 confirmed, no evidence of customer data leak |
| Cause | SSO credentials and sessions stolen via calls impersonating the IT help desk |
| Impact Scale | Medium |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Accounts/keys/sessions |
| ATT&CK Initial Access | T1078 (inferred) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- In early August it was reported that large hedge funds and private equity firms including Point72, Two Sigma, Millennium and Citadel were targeted by a wave of voice phishing attacks [Reported].
- Point72 told investors it had been attacked but there was no evidence of customer data leaking, and Two Sigma said it blocked an intrusion attempt [Official].
- Google Threat Intelligence Group (GTIG) tracks this activity as UNC6671 and said Mandiant was helping dozens of compromised organizations respond [Reported].

## 2. Attack Techniques

- The attackers called employees' personal mobile phones impersonating the company IT help desk and lured them to look-alike domains, saying passkey registration or an MFA setting change was needed. [Reported] ([BleepingComputer, Hedge fund attacks are the work of BlackFile-linked UNC6671 (2026.8)](https://bleepingcomputer.com/news/security/hedge-fund-cyberattacks-tied-to-blackfile-linked-unc6671-extortion-group))
- The look-alike domains hosted adversary-in-the-middle (AitM) phishing kits that intercepted credentials and session cookies in real time. [Reported] ([BleepingComputer, Hedge fund attacks are the work of BlackFile-linked UNC6671 (2026.8)](https://bleepingcomputer.com/news/security/hedge-fund-cyberattacks-tied-to-blackfile-linked-unc6671-extortion-group))
- Using the stolen Microsoft 365 and Okta SSO accounts, they entered the dashboard and pulled data with automated tools from every connected cloud service, deleting security alerts and password reset emails. [Reported] ([BleepingComputer, Hedge fund attacks are the work of BlackFile-linked UNC6671 (2026.8)](https://bleepingcomputer.com/news/security/hedge-fund-cyberattacks-tied-to-blackfile-linked-unc6671-extortion-group))
- GTIG said UNC6671 operated under the BlackFile name, now extorts under the names Redact, Pink, Helix and Falcon, and received more than 10.6 million dollars from January to May 2026. [Reported] ([BleepingComputer, Hedge fund attacks are the work of BlackFile-linked UNC6671 (2026.8)](https://bleepingcomputer.com/news/security/hedge-fund-cyberattacks-tied-to-blackfile-linked-unc6671-extortion-group))

## 3. Prevention Checkpoints

- **Help desk impersonation:** Do not let MFA or passkey re-registration start from a help desk call; have employees do it themselves in the internal portal.
- **Catching it earlier:** Cut the session immediately when a new-device MFA registration in SSO is followed by bulk downloads from several SaaS services.
- **Damage reduction:** Switch to phishing-resistant FIDO2 authentication, and detect mailbox rules and deletion of alert emails.

## References

- BleepingComputer, Hedge fund cyberattacks tied to BlackFile-linked UNC6671 extortion group (2026.8.6): https://bleepingcomputer.com/news/security/hedge-fund-cyberattacks-tied-to-blackfile-linked-unc6671-extortion-group

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
