# [Incident Record] SK Innovation E&S (SK이노베이션 E&S) (internal server)

> Summary: Alleged leak of about 15GB including account information and emails. Exploitation of a vulnerability in an aging server left without security updates for a long time.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0409-SK-INNOVATION-ES |
| Target | SK Innovation E&S (internal server) |
| Category | Domestic |
| Occurred | 2022.9.30 |
| Disclosed | 4.9 |
| Type | Server vulnerability attack |
| Damage | Alleged leak of about 15GB including account information and emails |
| Cause | Exploitation of a vulnerability in an aging server left without security updates for a long time |
| Impact Scale | Medium |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack (inferred) |
| Failed Control (practitioner view) | Patching |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 2022.9.30: Records show an aging server that had not received security updates for a long time was attacked through a vulnerability, and about 15GB including account information and emails was exfiltrated. [Reported]
- 2022.11: The company detected the intrusion through its own inspection but did not report it to the government, and the server was formatted and disposed of. [Reported]
- 3.26: It reported to the Korea Internet & Security Agency (KISA) after the National Assembly and government began fact-checking. [Reported]
- 4.9: Choi Min-hee (최민희), chair of the National Assembly Science, ICT, Broadcasting and Communications Committee, raised allegations of a four-year-late report and a cover-up based on KISA and company materials. The company explained it was unaware of the reporting obligation and that the deletion was not intentional. [Reported]

## 2. Attack Techniques

- National Assembly materials show a vulnerability in an aging server that had not received security updates for a long time was exploited, and about 15GB of internal account information, emails and other data on the server was leaked. [Reported] ([Youth Daily (청년일보), SK E&S suspected of covering up a hacking incident four years ago... belatedly reports after National Assembly questioning (2026.4.9)](https://www.youthdaily.co.kr/mobile/article.html?no=217101))
- It was reported that the breached server was formatted and disposed of without a backup, making on-site investigation by the Ministry of Science and ICT (MSIT) and KISA difficult. [Reported] ([Youth Daily, SK E&S suspected of covering up a hacking incident four years ago... belatedly reports after National Assembly questioning (2026.4.9)](https://www.youthdaily.co.kr/mobile/article.html?no=217101))

## 3. Prevention Checkpoints

- **Aging servers:** Find servers whose security updates have stopped using the asset inventory, and patch them or cut external access.
- **Incident response procedure:** Document the reporting decision procedure so that a report to the CISO leads to the legally required report (to KISA within 24 hours).
- **Evidence preservation:** Preserve disk images and logs of a breached server before formatting or disposing of it.

## References

- Youth Daily, SK E&S suspected of covering up a hacking incident four years ago... belatedly reports after National Assembly questioning (2026.4.9): https://www.youthdaily.co.kr/mobile/article.html?no=217101

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
