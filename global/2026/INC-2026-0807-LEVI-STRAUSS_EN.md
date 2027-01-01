# [Incident Record] Levi Strauss & Co. (apparel, USA)

> Summary: Internal files accessed via the work PCs of three employees who fell for social engineering. Some company information exfiltrated.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0807-LEVI-STRAUSS |
| Target | Levi Strauss & Co. (apparel, USA) |
| Category | Overseas |
| Occurred |  |
| Disclosed | 8.7 |
| Type | Data leak |
| Damage | Internal company information exfiltrated, no impact on consumer information |
| Cause | Work PCs accessed through social engineering targeting three employees |
| Impact Scale | Medium |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Accounts/keys/sessions |
| ATT&CK Initial Access | T1078 (inferred) |
| Evidence | [Overseas (Official)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Levi's disclosed a cyber incident in an SEC 8-K (Item 8.01) on August 7 [Official].
- Consumer information was not affected and there was no business interruption; it expected no material impact on results [Official].

## 2. Attack Techniques

- An outsider used social engineering techniques to access company-issued PCs of three employees and viewed internal files. [Official] ([SEC, Levi's 8-K (2026.8)](https://www.sec.gov/Archives/edgar/data/0000094845/000199937126017264/levi-8k_080726.htm))
- Initial findings confirmed some company information was accessed and exfiltrated. [Official] ([SEC, Levi's 8-K (2026.8)](https://www.sec.gov/Archives/edgar/data/0000094845/000199937126017264/levi-8k_080726.htm))
- The specific social engineering method (phone calls, helpdesk impersonation, etc.) was not disclosed. [Official] ([SEC, Levi's 8-K (2026.8)](https://www.sec.gov/Archives/edgar/data/0000094845/000199937126017264/levi-8k_080726.htm))

## 3. Prevention Checkpoints

- **Social engineering:** Verify identity through a separate channel such as a callback for remote support and account reset requests.
- **Catching it earlier:** Raise an immediate alert when unusual bulk file access or external transfers come from a single employee's PC.
- **Reducing damage:** Narrow each employee's file sharing permissions to their work scope so the blast radius stays small even if one account is compromised.

## References

- SEC, Levi Strauss & Co. Form 8-K (2026.8.7): https://www.sec.gov/Archives/edgar/data/0000094845/000199937126017264/levi-8k_080726.htm

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5 and Appendix C
