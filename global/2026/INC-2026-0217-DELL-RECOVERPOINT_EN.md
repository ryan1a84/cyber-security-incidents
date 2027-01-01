# [Incident Record] Dell RecoverPoint for VMs Zero-Day Exploited by UNC6201 (Multiple Countries)

> Summary: Root access seized on backup and recovery appliances, hidden since 2024. Hardcoded credential zero-day (CVE-2026-22769).

| Field | Value |
|---|---|
| Incident ID | INC-2026-0217-DELL-RECOVERPOINT |
| Target | Dell RecoverPoint for VMs Zero-Day Exploited by UNC6201 (Multiple Countries) |
| Category | Overseas |
| Occurred | Unknown |
| Disclosed | 2.17 |
| Type | Vulnerability exploitation |
| Damage | Root access seized on backup and recovery appliances, hidden since 2024 |
| Cause | Hardcoded credential zero-day (CVE-2026-22769) |
| Impact Scale | Medium |
| Attack Cost | High |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Accounts/keys/sessions |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Google Threat Intelligence Group (GTIG) and Mandiant disclosed that China-linked group UNC6201 had exploited a hardcoded credential vulnerability in Dell RecoverPoint for VMs as a zero-day since mid-2024 [Reported]. It was a long-term espionage campaign that resided with root privileges on virtualization backup and recovery appliances [Reported].

## 2. Attack Techniques

- CVE-2026-22769 is a hardcoded credential embedded in versions before 6.0.3.1 HF1; an attacker who knows it can access the OS without authentication and persist with root privileges. [Official] ([SecurityWeek, Dell RecoverPoint Zero-Day Exploited by Chinese Cyberespionage Group (2026.2)](https://www.securityweek.com/dell-recoverpoint-zero-day-exploited-by-chinese-cyberespionage-group/amp/))
- The attacker used this vulnerability for lateral movement, persistence and malware deployment; initial access is believed to have been via edge devices. [Reported] ([SecurityWeek, Dell RecoverPoint Zero-Day Exploited by Chinese Cyberespionage Group (2026.2)](https://www.securityweek.com/dell-recoverpoint-zero-day-exploited-by-chinese-cyberespionage-group/amp/))
- The attacker used the BRICKSTORM backdoor, switched to the C# backdoor GRIMBOLT from September 2025, and also used the SlayStyle web shell. [Reported] ([SecurityWeek, Dell RecoverPoint Zero-Day Exploited by Chinese Cyberespionage Group (2026.2)](https://www.securityweek.com/dell-recoverpoint-zero-day-exploited-by-chinese-cyberespionage-group/amp/))
- The attacker evaded detection by creating temporary 'ghost NICs' on VMs and then deleting them. [Reported] ([SecurityWeek, Dell RecoverPoint Zero-Day Exploited by Chinese Cyberespionage Group (2026.2)](https://www.securityweek.com/dell-recoverpoint-zero-day-exploited-by-chinese-cyberespionage-group/amp/))

## 3. Prevention Checkpoints

- **Backup appliances:** Patch backup and recovery appliances such as RecoverPoint immediately, and expose management interfaces only on the management network.
- **Catching it earlier:** Monitor outbound external communication from backup appliances and VM network configuration changes (NIC additions/deletions).
- **Acceptance inspection:** When adopting appliances, confirm with the manufacturer whether hardcoded accounts exist.

## References

- SecurityWeek, Dell RecoverPoint Zero-Day Exploited by Chinese Cyberespionage Group (2026.2): https://www.securityweek.com/dell-recoverpoint-zero-day-exploited-by-chinese-cyberespionage-group/amp/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
