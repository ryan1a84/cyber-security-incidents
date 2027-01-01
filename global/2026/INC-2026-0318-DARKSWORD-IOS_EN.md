# [Incident Record] DarkSword iOS exploit chain (Saudi Arabia, Türkiye, Malaysia, Ukraine)

> Summary: State-backed actors and a commercial surveillance vendor stole user data in 4 countries with an iPhone exploit chain triggered by visiting web pages.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0318-DARKSWORD-IOS |
| Target | DarkSword iOS exploit chain (Saudi Arabia, Türkiye, Malaysia, Ukraine) |
| Category | Overseas |
| Occurred | 2025.11 |
| Disclosed | 3.18 |
| Type | Mobile data theft |
| Damage | Messages, keychain and wallet data stolen from iOS 18.4–18.7 devices |
| Cause | Chain of 6 vulnerabilities via Safari (3 zero-days), watering hole |
| Impact Scale | Large |
| Attack Cost | High |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Patching |
| ATT&CK Initial Access | T1189 Drive-by Compromise (inferred) |
| Evidence | [Overseas (Official)] |
| Record Date | 2026-12-30 |

## 1. Incident Overview

- Google Threat Intelligence Group (GTIG) disclosed the iOS exploit chain DarkSword on March 18 [Official].
- At least 3 groups (UNC6748, Turkish surveillance vendor PARS Defense, and suspected Russian UNC6353) targeted users in Saudi Arabia, Türkiye, Malaysia and Ukraine from November 2025 [Official].

## 2. Attack Techniques

- The chain consisted of 6 vulnerabilities, of which CVE-2026-20700 (dyld PAC bypass), CVE-2025-43529 (JavaScriptCore) and CVE-2025-14174 (ANGLE) were used as zero-days. [Official] ([Google Threat Intelligence Group, Analysis of the DarkSword iOS exploit chain (2026.3)](https://cloud.google.com/blog/topics/threat-intelligence/darksword-ios-exploit-chain))
- The other three were already patched: CVE-2025-31277 (JavaScriptCore), CVE-2025-43510 and CVE-2025-43520 (iOS kernel). [Official] ([Google Threat Intelligence Group, DarkSword iOS Exploit Chain (2026.3)](https://cloud.google.com/blog/topics/threat-intelligence/darksword-ios-exploit-chain))
- Devices were infected via a fake Snapchat site, Turkish and Malaysian lure pages, and scripts planted on compromised Ukrainian websites (watering hole). [Official] ([Google Threat Intelligence Group, Analysis of the DarkSword iOS exploit chain (2026.3)](https://cloud.google.com/blog/topics/threat-intelligence/darksword-ios-exploit-chain))
- Malware such as GHOSTBLADE extracted iMessage, Telegram and WhatsApp records, keychain, location, photos, health data and cryptocurrency wallet information. [Official] ([Google Threat Intelligence Group, Analysis of the DarkSword iOS exploit chain (2026.3)](https://cloud.google.com/blog/topics/threat-intelligence/darksword-ios-exploit-chain))
- Apple fixed all 6 vulnerabilities by iOS 26.3, and GTIG added the distribution domains to Safe Browsing. [Official] ([Google Threat Intelligence Group, Analysis of the DarkSword iOS exploit chain (2026.3)](https://cloud.google.com/blog/topics/threat-intelligence/darksword-ios-exploit-chain))

## 3. Prevention Checkpoints

- **Device patching:** Enforce the latest iOS on work iPhones via MDM, and have high-risk users turn on Lockdown Mode.
- **Suspicious links:** Block access to shared links received via messengers and lure sites with DNS filtering.

## References

- Google Threat Intelligence Group, Analysis of the DarkSword iOS exploit chain (2026.3.18): https://cloud.google.com/blog/topics/threat-intelligence/darksword-ios-exploit-chain

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5 · Appendix C
