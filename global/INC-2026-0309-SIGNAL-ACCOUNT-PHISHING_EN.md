# [Incident Record] Signal/WhatsApp account takeover phishing campaign (multiple countries)

> Summary: Russia-linked group took over government and journalist messenger accounts via fake security chatbot and QR codes. Alert by Dutch intelligence agencies.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0309-SIGNAL-ACCOUNT-PHISHING |
| Target | Signal/WhatsApp account takeover phishing campaign (multiple countries) |
| Category | Overseas |
| Occurred | - |
| Disclosed | 3.9 |
| Type | Account takeover campaign |
| Damage | Signal accounts of government, military, and journalists taken over; conversations read, impersonation |
| Cause | SMS verification codes and PINs stolen via fake support chatbot, device-linking QR abused |
| Impact Scale | Small |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Accounts/keys/sessions |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Dutch intelligence agencies AIVD and MIVD issued an alert on March 9 about Signal and WhatsApp account takeover attacks and confirmed that government employees were targeted [Official].
- Signal said accounts of government officials and journalists were taken over by phishing, but its encryption and infrastructure were not breached [Official].

## 2. Attack Techniques

- The attacker impersonated a "Signal security support chatbot", claimed suspicious activity, obtained SMS verification codes and Signal PINs, and re-registered the accounts on their own devices. [Official] ([BleepingComputer, Dutch govt warns of Signal, WhatsApp account hijacking attacks (2026.3)](https://www.bleepingcomputer.com/news/security/dutch-govt-warns-of-signal-whatsapp-account-hijacking-attacks/))
- Using QR codes and links disguised as group or contact invitations, the attacker linked their device to victims' accounts and eavesdropped on conversations in real time; since victims could keep using the account, it was hard to notice. [Official] ([BleepingComputer, Dutch govt warns of Signal, WhatsApp account hijacking attacks (2026.3)](https://www.bleepingcomputer.com/news/security/dutch-govt-warns-of-signal-whatsapp-account-hijacking-attacks/))
- Reports linked it to a Russian state-backed group but did not name a specific group. [Reported] ([BleepingComputer, Dutch govt warns of Signal, WhatsApp account hijacking attacks (2026.3)](https://www.bleepingcomputer.com/news/security/dutch-govt-warns-of-signal-whatsapp-account-hijacking-attacks/))

## 3. Prevention Checkpoints

- **Verification code/PIN impersonation:** Include in training for officials and journalists that messenger operators never ask for verification codes or PINs, and turn on registration lock.
- **Linked device check:** Periodically check the linked device list of work messenger accounts and remove unknown devices.

## References

- BleepingComputer, Dutch govt warns of Signal, WhatsApp account hijacking attacks (2026.3.9): https://www.bleepingcomputer.com/news/security/dutch-govt-warns-of-signal-whatsapp-account-hijacking-attacks/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
