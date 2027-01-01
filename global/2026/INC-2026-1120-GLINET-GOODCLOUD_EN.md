# [Incident Record] GL.iNet GoodCloud remote management (multiple countries)

> Summary: Malware on many connected routers and KVMs (number of devices undisclosed). Malware distributed to customer devices via a vendor cloud messaging permission misconfiguration.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1120-GLINET-GOODCLOUD |
| Target | GL.iNet GoodCloud remote management (multiple countries) |
| Category | Overseas |
| Occurred | Undisclosed (detected 11.20) |
| Disclosed | 11.20 |
| Type | Supply chain |
| Damage | Malware on many connected routers and KVMs (number of devices undisclosed) |
| Cause | Malware distributed to customer devices via a vendor cloud messaging permission misconfiguration |
| Impact Scale | Large |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access (inferred) |
| ATT&CK Initial Access | T1199 (inferred) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- GL.iNet confirmed unauthorized access via its remote management cloud GoodCloud on November 20 and issued a security notice [Official].
- Malware was installed on some routers and KVMs connected to GoodCloud, and the number of affected devices is still being determined [Official].
- Inspection firm RemoteToHome examined about 200 routers and saw signs that most were infected by this attack or by a backdoor present since around 2025.9 [Reported].

## 2. Attack Techniques

- Due to a permission misconfiguration in GoodCloud's MQTT (EMQX) messaging, one client could send management messages to other users' devices. [Official] ([GL.iNet, 2026-11-20 GL.iNet Security Notice - GoodCloud / KVM / Routers (2026.11.20)](https://forum.gl-inet.com/t/2026-11-20-gl-inet-security-notice-goodcloud-kvm-routers/73056))
- The attacker used this path to install malware on connected devices, and the company closed the path on November 20. [Official] ([GL.iNet, 2026-11-20 GL.iNet Security Notice - GoodCloud / KVM / Routers (2026.11.20)](https://forum.gl-inet.com/t/2026-11-20-gl-inet-security-notice-goodcloud-kvm-routers/73056))
- RemoteToHome analyzed that the GoodCloud software executed commands from cloud messages without validation. [Reported] ([SecurityWeek, GL.iNet Routers, KVMs Compromised via Remote Management Service Flaw (2026.11)](https://securityweek.com/gl-inet-routers-kvms-compromised-via-remote-management-service-flaw))

## 3. Prevention Checkpoints

- **Remote management cloud:** Turn off the vendor cloud connection on devices that don't use it, and if used, verify per-device permission separation.
- **Infected devices:** Reinstall secure firmware without restoring settings and change all passwords and keys that were on the device.
- **KVM:** Also check PCs connected to KVMs for infection.

## References

- GL.iNet, 2026-11-20 GL.iNet Security Notice - GoodCloud / KVM / Routers (2026.11.20): https://forum.gl-inet.com/t/2026-11-20-gl-inet-security-notice-goodcloud-kvm-routers/73056
- SecurityWeek, GL.iNet Routers, KVMs Compromised via Remote Management Service Flaw (2026.11): https://securityweek.com/gl-inet-routers-kvms-compromised-via-remote-management-service-flaw

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
