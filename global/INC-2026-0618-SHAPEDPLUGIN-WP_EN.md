# [Incident Record] ShapedPlugin WordPress Pro Plugin Update Tampering (Multiple Countries)

> Summary: Backdoor distributed through the official update channel, stealing admin accounts, 2FA codes and SMTP information. Build and distribution pipeline breached.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0618-SHAPEDPLUGIN-WP |
| Target | ShapedPlugin WordPress Pro Plugin Update Tampering (Multiple Countries) |
| Category | Overseas |
| Occurred | 5.21 |
| Disclosed | 6.18 |
| Type | Supply chain |
| Damage | Backdoor in 3 Pro plugins; risk of customer site takeover |
| Cause | Vendor build and distribution pipeline breached |
| Impact Scale | Large |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Distribution integrity |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-30 |

## 1. Incident Overview

- Three paid (Pro) plugins from WordPress plugin vendor ShapedPlugin were distributed with a backdoor through the official update channel [Reported].
- Wordfence published its analysis, and CVE-2026-10735 (CVSS 7.5 by CISA; The Hacker News lists 9.8) was assigned. The free versions on WordPress.org are not affected [Reported].
- The vendor said there was no evidence of customer data access, and it rotated credentials, rebuilt its distribution infrastructure and notified customers who downloaded the affected builds [Official].

## 2. Attack Techniques

- Wordfence judged that "the attacker took control of the vendor's build and distribution pipeline," viewing it as a pipeline breach rather than contamination of individual packages. [Reported] ([The Hacker News, ShapedPlugin WordPress Pro plugins backdoored in supply chain attack (2026.6)](https://thehackernews.com/2026/06/shapedplugin-wordpress-pro-plugins.html))
- According to Wordfence data, the backdoor was injected into the Pro builds on May 21, and the first customer reports came on June 10. [Reported] ([BleepingComputer, ShapedPlugin update flow hacked to infect WordPress sites (2026.6.18)](https://www.bleepingcomputer.com/news/security/shapedplugin-update-flow-hacked-to-infect-wordpress-sites/))
- Real Testimonials Pro 3.2.5 was released clean on May 23, then swapped out under the same version number, and was replaced with 3.2.6 on June 16. [Reported] ([The Hacker News, ShapedPlugin WordPress Pro plugins backdoored in supply chain attack (2026.6)](https://thehackernews.com/2026/06/shapedplugin-wordpress-pro-plugins.html))
- On every admin page, the loader fetched a remote payload and installed it as a hidden plugin, exfiltrating plaintext passwords, 2FA codes, wp-config.php, SMTP accounts and WooCommerce orders from the last 3 months. It also left a web shell and a token-based REST endpoint. [Reported] ([The Hacker News, ShapedPlugin WordPress Pro plugins backdoored in supply chain attack (2026.6)](https://thehackernews.com/2026/06/shapedplugin-wordpress-pro-plugins.html))
- The vendor dropped its GitHub-based release workflow and moved its product file storage to a separate AWS environment. [Official] ([The Hacker News, ShapedPlugin WordPress Pro plugins backdoored in supply chain attack (2026.6)](https://thehackernews.com/2026/06/shapedplugin-wordpress-pro-plugins.html))

## 3. Prevention Checkpoints

- **Release integrity:** Keep distribution artifacts in immutable storage so files cannot be swapped under the same version number, and publish signatures and hashes.
- **Build pipeline permissions:** Replace release workflow tokens with least-privilege, short-lived tokens, and require separate approval for workflow changes.
- **Site operators:** Apply even paid plugin updates only after hash comparison, and catch hidden plugins and functions.php changes with integrity checks.

## References

- The Hacker News, ShapedPlugin WordPress Pro plugins backdoored in supply chain attack (2026.6.22): https://thehackernews.com/2026/06/shapedplugin-wordpress-pro-plugins.html
- BleepingComputer, ShapedPlugin update flow hacked to infect WordPress sites (2026.6.18): https://www.bleepingcomputer.com/news/security/shapedplugin-update-flow-hacked-to-infect-wordpress-sites/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
