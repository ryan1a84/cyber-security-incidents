# [Incident Record] Popup Maker WordPress plugin notice feed (multiple countries)

> Summary: ~300k sites on old versions exposed to a rogue plugin. Official notice feed poisoned, run in admin sessions.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1214-POPUP-MAKER-WORDPRESS |
| Target | Popup Maker WordPress plugin notice feed (multiple countries) |
| Category | Overseas |
| Occurred | 12.13 |
| Disclosed | 12.14 |
| Type | Supply chain |
| Damage | ~300k sites on old versions exposed to a rogue plugin |
| Cause | Official notice feed poisoned, run in admin sessions |
| Impact Scale | Large |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Distribution integrity |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- A malicious script was placed in the official notice feed that Popup Maker, a WordPress plugin with about 600,000 installs, shows in the admin dashboard. The first rogue plugin upload was seen late on December 13 (UTC). [Reported]
- Versions 1.17.1 to 1.24.0 are affected, leaving about 300,000 sites exposed. The number actually infected is undisclosed. Version 1.25.0 removes the remote notice feature. [Reported]

## 2. Attack Techniques

- When an administrator opened a page showing the notice, the script used the admin session to install a fake plugin called WP Uploads Manager. [Reported] ([BleepingComputer, Hackers poison Popup Maker plugin feed to backdoor WordPress websites (2026.12)](https://bleepingcomputer.com/news/security/hackers-poison-popup-maker-plugin-feed-to-backdoor-wordpress-websites))
- The rogue plugin offered PHP execution, file management and hidden admin accounts and sent login data to the attacker. How the feed was breached is undisclosed. [Reported] ([BleepingComputer, Hackers poison Popup Maker plugin feed to backdoor WordPress websites (2026.12)](https://bleepingcomputer.com/news/security/hackers-poison-popup-maker-plugin-feed-to-backdoor-wordpress-websites))
- Where we looked: BleepingComputer, reports citing Wordfence (the Wordfence post body could not be read).

## 3. Prevention Checkpoints

- **Update outside wp-admin:** Update to 1.25.0 or later with WP-CLI or hosting tools instead of opening the dashboard.
- **Remove leftovers:** Updating leaves the rogue plugin in place, so compare plugin and admin lists and delete unknown entries.

## References

- BleepingComputer, Hackers poison Popup Maker plugin feed to backdoor WordPress websites (2026.12.14): https://bleepingcomputer.com/news/security/hackers-poison-popup-maker-plugin-feed-to-backdoor-wordpress-websites

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
