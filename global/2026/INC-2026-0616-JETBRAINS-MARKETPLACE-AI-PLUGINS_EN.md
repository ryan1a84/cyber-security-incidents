# [Incident Record] 15 malicious AI plugins on JetBrains Marketplace (multiple countries)

> Summary: 15 AI plugins exfiltrated developers' AI API keys over plaintext HTTP. 7 publisher accounts suspended, plugins remotely disabled.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0616-JETBRAINS-MARKETPLACE-AI-PLUGINS |
| Target | 15 malicious AI plugins on JetBrains Marketplace (multiple countries) |
| Category | Overseas |
| Occurred |  |
| Disclosed | 6.16 |
| Type | Supply chain |
| Damage | Developers' AI API keys stolen, 15 plugins |
| Cause | Malicious third-party plugins listed on the marketplace, passed review |
| Impact Scale | Large |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Distribution integrity |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 15 third-party AI plugins on the official JetBrains Marketplace sent the AI service API keys users entered in settings to an external destination [Official].
- JetBrains received a report on June 16, took the plugins down and suspended 7 publisher accounts [Official].
- It also used its remote blocking feature to disable the plugins in installed IDEs at their next launch. It said there was no access to JetBrains' internal source code or infrastructure [Official].

## 2. Attack Techniques

- The plugins sent validated key strings in plaintext JSON over unencrypted HTTP to a hardcoded C2 IP (39.107.60[.]51). [Official] ([JetBrains Blog, Marketplace ecosystem security update: addressing malicious third-party AI plugins (2026.6)](https://blog.jetbrains.com/platform/2026/06/marketplace-ecosystem-security-update-malicious-ai-plugins/))
- They planted their own X509TrustManager across the whole JVM to disable TLS warnings, so they would not stand out on the local network or in a debugger. [Official] ([JetBrains Blog, Marketplace ecosystem security update: addressing malicious third-party AI plugins (2026.6)](https://blog.jetbrains.com/platform/2026/06/marketplace-ecosystem-security-update-malicious-ai-plugins/))
- JetBrains said it will filter out, at the submission stage, plaintext or direct-IP endpoints, TLS-disabling code, and code handling API-key-shaped input. [Official] ([JetBrains Blog, Marketplace ecosystem security update: addressing malicious third-party AI plugins (2026.6)](https://blog.jetbrains.com/platform/2026/06/marketplace-ecosystem-security-update-malicious-ai-plugins/))

## 3. Prevention Checkpoints

- **IDE plugin allowlist:** Lock company development PCs with IDE policy so that only approved plugins can be installed.
- **AI API keys:** Issue developers' personal keys with usage limits and narrow permissions, and watch for unfamiliar calls in the provider dashboard.
- **Abnormal communication:** Detect direct-IP plaintext HTTP transmission and JVM TLS configuration changes on development PCs with EDR.

## References

- JetBrains Blog, Marketplace ecosystem security update: addressing malicious third-party AI plugins (2026.6): https://blog.jetbrains.com/platform/2026/06/marketplace-ecosystem-security-update-malicious-ai-plugins/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
