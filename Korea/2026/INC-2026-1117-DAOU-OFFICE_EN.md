# [Incident Record] Daou Tech (다우기술) (Daou Office (다우오피스))

> Summary: Malware on users' PCs; concern over leak of saved accounts and passwords. Malicious files installed via PC messenger auto-update.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1117-DAOU-OFFICE |
| Target | Daou Tech (Daou Office) |
| Category | Domestic |
| Occurred | 11.15–11.16 |
| Disclosed | 11.17 |
| Type | Supply chain (update tampering) |
| Damage | Malware on users' PCs; concern over leak of saved accounts and passwords |
| Cause | Malicious files installed via PC messenger auto-update |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Distribution integrity |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-31 |

## 1. Incident Overview

- Malicious files installed via PC messenger auto-update
- Malicious files distributed for about 16 hours 40 minutes, from 11.15 16:45 to 11.16 09:25 [Official]
- Administrator account DaouSupport created and RDP enabled; browser-saved accounts could be stolen [Official]
- Ver.4.5.12 released, infection check function provided, password change advised [Official]
- 12.30: MetaEncryptor published mail backups of one employee each from Hansak, KCC Information & Communication, iCommer, Doowon Precision and Shinwoo ENG. All five were found to use Daou Office mail, and one company confirmed the address belongs to a current employee. A link to the Daou Office incidents is unconfirmed. [Reported]

## 2. Attack Techniques

- When the malicious program ran, it recreated the DaouSupport account and RDP settings every 30 minutes [Reported] ([Digital Daily (디지털데일리), Another Daou Office security incident… malicious files distributed via PC messenger update (2026.11.19)](https://www.ddaily.co.kr/page/view/2026111913591881206))
- Traces of multiple malicious file installations along with RDP execution were found on infected PCs [Reported] ([Boannews (보안뉴스), Daou Office PC messenger update security incident (2026.11.17)](https://www.boannews.com/news/articleView.html?idxno=147323))
- An expert saw it as a case of malware spreading to customers via a patch management system (PMS) [Inferred] ([Boannews, Daou Office PC messenger update security incident (2026.11.17)](https://www.boannews.com/news/articleView.html?idxno=147323))
- On 10.29 Hanyang Securities was breached via a pre-patch Daou Office access control vulnerability (zero-day) [Reported] ([Boannews, Bithumb and Hanyang Securities hacks were Daou Office zero-day attacks (2026.11.04)](https://www.boannews.com/news/articleView.html?idxno=147008))
- Vulnerable versions are Daou Office 3.6.8.5 and earlier; KISA recommended patching on 10.30 [Official] ([Boannews, Bithumb and Hanyang Securities hacks were Daou Office zero-day attacks (2026.11.04, citing KISA advisory)](https://www.boannews.com/news/articleView.html?idxno=147008))
- How the malicious files were inserted into the messenger, and any link to the October groupware breach, are undisclosed [Reported] ([Digital Daily, Another Daou Office security incident… malicious files distributed via PC messenger update (2026.11.19)](https://www.ddaily.co.kr/page/view/2026111913591881206))
- Signs that some Korean companies named by MetaEncryptor use Daou Office mail; no direct evidence of a link [Inferred] ([Dailysecu (데일리시큐), Signs that 3 Korean companies named by MetaEncryptor use Daou Office (2026.12.15)](https://www.dailysecu.com/news/articleView.html?idxno=210263))
- Beyond the above, the intrusion method and vulnerability type are undisclosed.
  - Where we looked: Daou Office official notice (only checked items and measures, no cause stated); Dailysecu 11.19 (explicitly states intrusion path into the distribution system unconfirmed); Financial News 11.27 (general supply chain discussion); search 'Daou Office update malware analysis' — no ASEC or Genians analysis found; search: Daou Office messenger update server hack cause investigation results; search: Daou Office malware supply chain attack North Korea attribution analysis (no ASEC or Genians analysis found)

## 3. Prevention Checkpoints

- **Cause undisclosed:** First review access paths to the update distribution server and signature verification of distributed files.
- **User PCs:** Detect creation of new administrator accounts and changes enabling RDP.

## References

- Daou Office, Windows PC messenger security incident: check and remediation notice (2026.11.17): https://daouoffice.com/edm/messenger-security.html
- Dailysecu, Daou Office PC messenger update path hacked (2026.11.19): https://www.dailysecu.com/news/articleView.html?idxno=209628
- Sisa Journal (시사저널), Daou Office on 'alert' with update malware following hack (2026.11.19): https://www.sisajournal.com/news/articleView.html?idxno=394639
- Digital Daily, Another Daou Office security incident… malicious files distributed via PC messenger update (2026.11.19): https://www.ddaily.co.kr/page/view/2026111913591881206
- Boannews, Daou Office PC messenger update security incident (2026.11.17): https://www.boannews.com/news/articleView.html?idxno=147323
- Boannews, Bithumb and Hanyang Securities hacks were Daou Office zero-day attacks (2026.11.04): https://www.boannews.com/news/articleView.html?idxno=147008
- Dailysecu, Signs that 3 Korean companies named by MetaEncryptor use Daou Office (2026.12.15): https://www.dailysecu.com/news/articleView.html?idxno=210263
- Boannews, Data from 5 claimed ransomware victims was Daou Office customers' staff mail (2026.12.30): https://www.boannews.com/news/articleView.html?idxno=148367

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2, 3.8, 4.5
