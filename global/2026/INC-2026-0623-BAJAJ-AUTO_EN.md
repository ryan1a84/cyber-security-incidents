# [Incident Record] Bajaj Auto (India)

> Summary: Ransomware infection of headquarters and subsidiary systems; scope of impact undisclosed. Path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0623-BAJAJ-AUTO |
| Target | Bajaj Auto (India) |
| Category | Overseas |
| Occurred | Unknown |
| Disclosed | 6.23 |
| Type | Ransomware |
| Damage | Headquarters and subsidiary systems infected; scope of impact undisclosed |
| Cause | Ransomware; path undisclosed |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Bajaj Auto, India's second-largest two-wheeler maker, announced a ransomware infection via a stock exchange disclosure [Official].
- Systems of the headquarters and its wholly owned subsidiary Bajaj Auto Technology were both hit [Official].
- It did not disclose the impact on production and sales or whether data leaked [Reported].

## 2. Attack Techniques

- On June 23, under SEBI disclosure rules (Regulation 30), it disclosed that headquarters and subsidiary systems were hit by a ransomware attack. [Official] ([Autocar Professional, Bajaj Auto reports ransomware attack, says operations safeguarded after swift response (2026.6)](https://www.autocarpro.in/news/bajaj-auto-reports-ransomware-attack-says-operations-safeguarded-after-swift-response-133210))
- It said internal teams and external security experts immediately moved to contain it, which has been effective so far, and it reported to CERT-In. [Official] ([Autocar Professional, Bajaj Auto reports ransomware attack, says operations safeguarded after swift response (2026.6)](https://www.autocarpro.in/news/bajaj-auto-reports-ransomware-attack-says-operations-safeguarded-after-swift-response-133210))
- Impact on production, sales and the supply chain, whether data leaked, and the attacking group were not disclosed. [Reported] ([Autocar Professional, Bajaj Auto reports ransomware attack, says operations safeguarded after swift response (2026.6)](https://www.autocarpro.in/news/bajaj-auto-reports-ransomware-attack-says-operations-safeguarded-after-swift-response-133210))
- The intrusion method and vulnerability type are undisclosed.
- Where we looked: Autocar Professional, cm-alliance June 2026 incident roundup (citing Economic Times).

## 3. Prevention Checkpoints

- **Cause undisclosed:** Since headquarters and the R&D subsidiary were infected together, start by reviewing trust connections between affiliates and shared admin accounts.
- **Production network separation:** Check network separation so that an office network infection does not spread to factory MES.

## References

- Autocar Professional, Bajaj Auto reports ransomware attack, says operations safeguarded after swift response (2026.6.23): https://www.autocarpro.in/news/bajaj-auto-reports-ransomware-attack-says-operations-safeguarded-after-swift-response-133210

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
