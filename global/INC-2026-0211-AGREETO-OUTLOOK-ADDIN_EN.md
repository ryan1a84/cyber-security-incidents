# [Incident Record] Outlook Add-in AgreeTo Hijack Phishing (Multiple Countries)

> Summary: About 4,000 MS accounts and card numbers stolen. Phishing screen injected by re-claiming an abandoned developer Vercel address.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0211-AGREETO-OUTLOOK-ADDIN |
| Target | Outlook Add-in AgreeTo Hijack Phishing (Multiple Countries) |
| Category | Overseas |
| Occurred | Unknown |
| Disclosed | 2.11 |
| Type | Supply chain |
| Damage | About 4,000 MS accounts and card numbers stolen |
| Cause | Phishing screen injected by re-claiming an abandoned developer Vercel address |
| Impact Scale | Large |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Distribution integrity |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- AgreeTo, an Outlook scheduling add-in listed in Microsoft's official store, turned into a phishing tool while its developer had abandoned it, and about 4,000 MS accounts were stolen [Reported]. Microsoft said it removed the add-in from the store and took steps to protect affected customers [Official].

## 2. Attack Techniques

- AgreeTo had been in the store since December 2022 and loaded its UI from the developer's Vercel address (outlook-one.vercel.app). After the developer walked away, the attacker took over this address and uploaded a phishing kit. [Reported] ([BleepingComputer, Microsoft Store Outlook add-in hijacked to steal 4,000 Microsoft accounts (2026.2)](https://www.bleepingcomputer.com/news/security/microsoft-store-outlook-add-in-hijacked-to-steal-4-000-microsoft-accounts/))
- Office add-ins have only their manifest checked and signed at approval, and content loaded afterwards is not re-verified, so the approved add-in displayed a fake MS login screen as is. [Reported] ([BleepingComputer, Microsoft Store Outlook add-in hijacked to steal 4,000 Microsoft accounts (2026.2)](https://www.bleepingcomputer.com/news/security/microsoft-store-outlook-add-in-hijacked-to-steal-4-000-microsoft-accounts/))
- Koi Security said about 4,000 MS accounts along with card numbers and answers to bank security questions were sent to a Telegram bot, and that the attacker was actually testing the stolen accounts. [Reported] ([BleepingComputer, Microsoft Store Outlook add-in hijacked to steal 4,000 Microsoft accounts (2026.2)](https://www.bleepingcomputer.com/news/security/microsoft-store-outlook-add-in-hijacked-to-steal-4-000-microsoft-accounts/))
- Microsoft said it removed the add-in from the store, took steps to protect potentially affected customers, and would strengthen its ability to catch such behavior in advance. [Official] ([BleepingComputer, Microsoft Store Outlook add-in hijacked to steal 4,000 Microsoft accounts (2026.2)](https://www.bleepingcomputer.com/news/security/microsoft-store-outlook-add-in-hijacked-to-steal-4-000-microsoft-accounts/))

## 3. Prevention Checkpoints

- **Add-in management:** Keep a list of Outlook and browser add-ins allowed in the organization, and for those that load remote content, regularly check whether the developer is still active.
- **Hosting addresses:** If your product uses an external hosting address, keep holding the address/domain when the service ends, or take down the app along with it.
- **Reducing damage:** Use phishing-resistant MFA (FIDO2) to block login windows shown inside add-ins.

## References

- BleepingComputer, Microsoft Store Outlook add-in hijacked to steal 4,000 Microsoft accounts (2026.2): https://www.bleepingcomputer.com/news/security/microsoft-store-outlook-add-in-hijacked-to-steal-4-000-microsoft-accounts/
- CM-Alliance, February 2026: Recent Cyber Attacks, Data Breaches, Ransomware Attacks (2026.3): https://www.cm-alliance.com/cybersecurity-blog/february-2026-recent-cyber-attacks-data-breaches-ransomware-attacks

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
