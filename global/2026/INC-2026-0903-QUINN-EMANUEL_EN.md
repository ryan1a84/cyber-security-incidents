# [Incident Record] Quinn Emanuel law firm (USA)

> Summary: At major US law firm Quinn Emanuel, one account was breached through social engineering and files stored in one software application were viewed without authorization. Files of a litigation opponent (Muddy Waters) were also included.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0903-QUINN-EMANUEL |
| Target | Quinn Emanuel law firm (USA) |
| Category | Overseas |
| Occurred | 8.14 |
| Disclosed | 9.3 |
| Type | Data leak |
| Damage | Some litigation-related client documents leaked (scale undisclosed) |
| Cause | One user account taken over through social engineering, access to files stored in an app |
| Impact Scale | Small |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Accounts/keys/sessions |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Quinn Emanuel is a major US litigation law firm. The firm stated that on August 14 a third party used one account to access files stored in one software application, and some client documents were affected [Official].
- Around the same time, McDermott also reported a social engineering incident affecting one user to the Vermont Attorney General, in a series of incidents targeting major US law firms [Reported].

## 2. Attack Techniques

- The firm described it as "unauthorized access to files stored in one software application through one temporarily compromised user account". [Official] ([Cybernews, Quinn Emanuel, McDermott data breaches (citing Reuters) (2026.9)](https://cybernews.com/security/quinn-emanuel-mcdermott-data-breaches/))
- Both firms called them social engineering incidents but did not disclose the specific method, such as phishing or phone impersonation. [Reported] ([Cybernews, Quinn Emanuel, McDermott data breaches (citing Reuters) (2026.9)](https://cybernews.com/security/quinn-emanuel-mcdermott-data-breaches/))
- According to a letter dated August 25, some Muddy Waters files obtained in Florida litigation were affected. [Reported] ([Cybernews, Quinn Emanuel, McDermott data breaches (citing Reuters) (2026.9)](https://cybernews.com/security/quinn-emanuel-mcdermott-data-breaches/))
- The firm said it notified affected parties, that there is no further unauthorized access, and that it informed law enforcement. [Official] ([Cybernews, Quinn Emanuel, McDermott data breaches (citing Reuters) (2026.9)](https://cybernews.com/security/quinn-emanuel-mcdermott-data-breaches/))
- GRC Solutions classified this as a phishing/social engineering incident disclosed on September 3. [Reported] ([GRC Solutions, Global data breaches and cyber attacks in September 2026 (2026.10)](https://grcsolutions.io/global-data-breaches-and-cyber-attacks-in-september-2026/))

## 3. Prevention Checkpoints

- **User accounts:** Apply phishing-resistant MFA to document management app logins, and require identity verification again for resets via the helpdesk.
- **Document storage:** Raise an immediate alert when one account downloads more matter files than usual.
- **Damage reduction:** Split permissions so sensitive files, such as opposing parties' materials, can only be opened by those assigned to the matter.

## References

- Cybernews, Quinn Emanuel, McDermott data breaches (citing Reuters) (2026.9.4): https://cybernews.com/security/quinn-emanuel-mcdermott-data-breaches/
- GRC Solutions, Global data breaches and cyber attacks in September 2026 (2026.10): https://grcsolutions.io/global-data-breaches-and-cyber-attacks-in-september-2026/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
