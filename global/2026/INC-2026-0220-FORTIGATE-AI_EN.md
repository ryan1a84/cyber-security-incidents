# [Incident Record] AI-Assisted Mass Compromise of 600-Plus FortiGate Devices (55 countries)

> Summary: 600-plus FortiGate devices in 55 countries taken over, AD credentials stolen. Exposed management ports and weak single-factor passwords.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0220-FORTIGATE-AI |
| Target | AI-assisted mass compromise of 600-plus FortiGate devices (55 countries) |
| Category | Overseas |
| Occurred | 1.11 |
| Disclosed | 2.20 |
| Type | Account takeover |
| Damage | 600-plus FortiGate devices in 55 countries taken over, AD credentials stolen |
| Cause | Exposed management ports and weak single-factor passwords |
| Impact Scale | Large |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Accounts/keys/sessions |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred) |
| Evidence | [Overseas (Official)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Amazon Threat Intelligence disclosed that a Russian-speaking, financially motivated attacker automated attacks with commercial generative AI and took over 600-plus FortiGate devices in 55 countries in 5 weeks [Official]. What was breached was not a vulnerability but exposed management ports and weak passwords [Official].

## 2. Attack Techniques

- From January 11 to February 18, the attacker scanned management ports 443, 8443, 10443 and 4443 and logged in with commonly reused passwords; no FortiGate vulnerability was exploited. [Official] ([AWS Security Blog, AI-augmented threat actor accesses FortiGate devices at scale (2026.2)](https://aws.amazon.com/blogs/security/ai-augmented-threat-actor-accesses-fortigate-devices-at-scale))
- VPN and admin credentials and network topology were obtained from stolen configuration files. [Official] ([AWS Security Blog, AI-augmented threat actor accesses FortiGate devices at scale (2026.2)](https://aws.amazon.com/blogs/security/ai-augmented-threat-actor-accesses-fortigate-devices-at-scale))
- Inside the network, DCSync was performed with Meterpreter and mimikatz to extract NTLM hashes and, in some cases, the entire domain credential database. [Official] ([AWS Security Blog, AI-augmented threat actor accesses FortiGate devices at scale (2026.2)](https://aws.amazon.com/blogs/security/ai-augmented-threat-actor-accesses-fortigate-devices-at-scale))
- Veeam backup servers were also attacked, apparently as a pre-ransomware step, and when hitting a hardened target the attacker quickly moved elsewhere. [Official] ([AWS Security Blog, AI-augmented threat actor accesses FortiGate devices at scale (2026.2)](https://aws.amazon.com/blogs/security/ai-augmented-threat-actor-accesses-fortigate-devices-at-scale))
- At least 2 commercial LLMs were used for attack planning, tool development and command generation; it was assessed as a case of a low-skill attacker scaling up with AI. [Official] ([AWS Security Blog, AI-augmented threat actor accesses FortiGate devices at scale (2026.2)](https://aws.amazon.com/blogs/security/ai-augmented-threat-actor-accesses-fortigate-devices-at-scale))

## 3. Prevention Checkpoints

- **Management ports:** Close firewall management interfaces to the internet and put MFA on admin accounts.
- **Catching it earlier:** Detect spikes in management port login failures and configuration backup downloads.
- **Reducing damage:** Regularly change VPN and admin passwords contained in firewall configs, and separate backup servers from the domain.

## References

- AWS Security Blog, AI-augmented threat actor accesses FortiGate devices at scale (2026.2): https://aws.amazon.com/blogs/security/ai-augmented-threat-actor-accesses-fortigate-devices-at-scale

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
