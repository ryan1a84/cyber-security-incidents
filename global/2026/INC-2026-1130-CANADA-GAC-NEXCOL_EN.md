# [Incident Record] Global Affairs Canada (export control permit system NEXCOL, Canada)

> Summary: About 4,600 individuals and organizations, about 125,000 documents affected. Unauthorized activity by attackers using AI-enabled tools, path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1130-CANADA-GAC-NEXCOL |
| Target | Global Affairs Canada (export control permit system NEXCOL, Canada) |
| Category | Overseas |
| Occurred | 11.25 detected |
| Disclosed | 11.30 |
| Type | Data leak |
| Damage | About 4,600 individuals and organizations, about 125,000 documents affected |
| Cause | Unauthorized activity by attackers using AI-enabled tools, path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- 11.25: Unauthorized activity was found in NEXCOL, where exporters apply for permits. The service was cut and restored on 11.28. [Reported]
- The government disclosed it on 11.30. The foreign minister gave the scale on 12.1, and those affected were contacted. [Reported]
- A national defence recruitment platform was also targeted. The government declined to name the attacker. [Reported]

## 2. Attack Techniques

- The government said the attackers appeared to use AI-enabled tools. The initial access method is undisclosed. [Reported] ([BankInfoSecurity, AI-Enabled Hackers Breach Canada's Export Control System (2026.12.01)](https://www.bankinfosecurity.com/ai-enabled-hackers-breach-canadas-export-control-system-a-33560))
- Where we looked: BankInfoSecurity, Al Jazeera, CTC News.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Move attachments of permit systems to separate storage that the application server cannot read freely.
- **Automated attacks:** Correlate and alert on requests that probe many functions in a short time.
- **Exporters:** Prepare for phishing that quotes items or customers from permit applications.

## References

- BankInfoSecurity, AI-Enabled Hackers Breach Canada's Export Control System (2026.12.01): https://www.bankinfosecurity.com/ai-enabled-hackers-breach-canadas-export-control-system-a-33560
- Al Jazeera, Canada reveals 125,000 global affairs files were breached in cyberattacks (2026.12.02): https://aljazeera.com/news/2026/12/2/canada-reveals-125000-global-affairs-files-were-breached-in-cyberattacks

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
