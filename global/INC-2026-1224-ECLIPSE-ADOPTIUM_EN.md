# [Incident Record] Eclipse Adoptium (Temurin OpenJDK distribution, open source)

> Summary: Signing key leaked, JDK 17 listing altered, API offline. Bot accounts used to print CI secrets to public logs.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1224-ECLIPSE-ADOPTIUM |
| Target | Eclipse Adoptium (Temurin OpenJDK distribution, open source) |
| Category | Overseas |
| Occurred | 12.24 |
| Disclosed | 12.24 |
| Type | Supply chain |
| Damage | Signing key leaked, JDK 17 listing altered, API offline |
| Cause | Bot accounts used to print CI secrets to public logs |
| Impact Scale | Large |
| Attack Cost | Medium (inferred) |
| Initial Access Path (attacker view) | Use of accounts/keys (inferred) |
| Failed Control (practitioner view) | Distribution integrity |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- GitHub bot accounts of Eclipse Adoptium, which builds the Temurin Java distribution, were abused on December 24 and CI secrets including a signing key were exposed in public logs. [Reported]
- Using the leaked key, the attacker replaced the marketplace download address of JDK 17.0.21.1 for Linux with an outside address and reverted it about four minutes later. No release file was found altered. [Reported]
- Adoptium rotated the secrets and took its download API offline, which broke builds in some projects. [Reported]

## 2. Attack Techniques

- Workflows under two bot accounts printed secrets as decimal numbers, which GitHub's log masking did not catch. [Reported] ([The Hacker News, Leaked Adoptium Key Used to Sign Temurin 17 Marketplace Listing with Altered Download URL (2026.12)](https://thehackernews.com/2026/12/leaked-adoptium-key-used-to-sign.html))
- Sixty-one commits hit 11 repositories and the change was merged without review. How the bot accounts were compromised is unknown. [Reported] ([The Hacker News, Leaked Adoptium Key Used to Sign Temurin 17 Marketplace Listing with Altered Download URL (2026.12)](https://thehackernews.com/2026/12/leaked-adoptium-key-used-to-sign.html))
- Where we looked: The Hacker News, reports citing StepSecurity and SafeDep.

## 3. Prevention Checkpoints

- **No self-merge for bots:** Stop bots from merging their own pull requests and keep signing keys in an environment that needs human approval.
- **Verify JDK downloads:** Check the official SHA-256 and GPG signature when pipelines download a JDK (verify-signature in setup-java).

## References

- The Hacker News, Leaked Adoptium Key Used to Sign Temurin 17 Marketplace Listing with Altered Download URL (2026.12.25): https://thehackernews.com/2026/12/leaked-adoptium-key-used-to-sign.html

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
