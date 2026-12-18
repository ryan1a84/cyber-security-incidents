# [Incident Record] WaterPlum fake job interview campaign (about 100 countries)

> Summary: North Korea-linked WaterPlum infected 30,000 developer devices in about 100 countries with fake job interviews and coding tests and siphoned off about JPY 1.7 billion in crypto assets. Joint advisory by Japan, the US, Australia and Germany.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0918-WATERPLUM-FAKE-INTERVIEW |
| Target | WaterPlum fake job interview campaign (about 100 countries) |
| Category | Overseas |
| Occurred | 2025.12–July |
| Disclosed | 9.18 |
| Type | Malware campaign |
| Damage | 30,000 devices infected, 7,000 crypto wallets and about USD 10.71 million stolen |
| Cause | Fake interviews and coding tests used to induce execution of malicious npm and VS Code projects |
| Impact Scale | Large |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Use of accounts/keys (inferred) |
| Failed Control (practitioner view) | Distribution integrity (inferred) |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Authorities in Japan, the US, Australia and Germany disclosed the North Korea-linked WaterPlum (Contagious Interview) campaign in a joint advisory. From December 2025 to July 2026 it infected more than 30,000 devices in about 100 countries [Official].
- Funds or account information from more than 7,000 crypto wallets were extracted, and about JPY 1.7 billion (USD 10.71 million) went to North Korea [Reported].

## 2. Attack Techniques

- The attackers impersonated AI, crypto asset and NFT companies or recruiting and freelance platforms to lure job seekers into fake interviews and coding tests. [Reported] ([BleepingComputer, North Korean WaterPlum hackers infected 30,000 devices worldwide (2026.9)](https://www.bleepingcomputer.com/news/security/north-korean-waterplum-hackers-infected-30-000-devices-worldwide/))
- They had targets download projects or run code on the pretext of "fixing a video conference problem", hiding malware in npm packages. [Reported] ([BleepingComputer, North Korean WaterPlum hackers infected 30,000 devices worldwide (2026.9)](https://www.bleepingcomputer.com/news/security/north-korean-waterplum-hackers-infected-30-000-devices-worldwide/))
- StoatWaffle spread through malicious VS Code projects; when the folder is opened and "Trust" is clicked, a configuration file executes code. [Reported] ([BleepingComputer, North Korean WaterPlum hackers infected 30,000 devices worldwide (2026.9)](https://www.bleepingcomputer.com/news/security/north-korean-waterplum-hackers-infected-30-000-devices-worldwide/))
- BeaverTail, InvisibleFerret, OtterCookie, OtterCandy and others stole browser credentials, keystrokes, and wallet private keys and seed phrases. [Reported] ([BleepingComputer, North Korean WaterPlum hackers infected 30,000 devices worldwide (2026.9)](https://www.bleepingcomputer.com/news/security/north-korean-waterplum-hackers-infected-30-000-devices-worldwide/))
- Infected PCs can serve as a foothold into employer and client networks, and there are signs of sharing IPs and IDs with North Korean IT worker infiltration groups. [Reported] ([BleepingComputer, North Korean WaterPlum hackers infected 30,000 devices worldwide (2026.9)](https://www.bleepingcomputer.com/news/security/north-korean-waterplum-hackers-infected-30-000-devices-worldwide/))
- CM Alliance listed it as a campaign disclosed on September 18. [Reported] ([CM Alliance, Major Cyber Attacks, Data Breaches, Ransomware Attacks: September 2026 (2026.10)](https://www.cm-alliance.com/cybersecurity-blog/major-cyber-attacks-data-breaches-ransomware-attacks-september-2026))

## 3. Prevention Checkpoints

- **Developer PCs:** Open assignments and projects received from outside only in isolated VMs or containers, and set VS Code Workspace Trust to deny by default.
- **Catch it earlier:** Use EDR to detect npm install scripts and access to browser credentials and wallet files on developer PCs.
- **Reduce damage:** Do not leave company cloud keys and production accounts on developer PCs for long, and accept remote support requests during recruiting only through official channels.

## References

- BleepingComputer, North Korean WaterPlum hackers infected 30,000 devices worldwide (2026.9.19): https://www.bleepingcomputer.com/news/security/north-korean-waterplum-hackers-infected-30-000-devices-worldwide/
- CM Alliance, Major Cyber Attacks, Data Breaches, Ransomware Attacks: September 2026 (2026.10): https://www.cm-alliance.com/cybersecurity-blog/major-cyber-attacks-data-breaches-ransomware-attacks-september-2026

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5 · Appendix C
