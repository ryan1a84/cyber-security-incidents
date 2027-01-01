# [Incident Record] Caring (케어링) (internal data lookup tool)

> Summary: Seniors' health information, long-term care grades, etc.; some resident registration numbers in memo fields. Authentication bypass via an internal lookup tool vulnerability; lookups made with an existing account.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1119-CARING |
| Target | Caring (케어링) (internal data lookup tool) |
| Category | Domestic |
| Occurred | 8.11 |
| Disclosed | 11.19 |
| Type | Authentication bypass |
| Damage | Seniors' health information, long-term care grades, etc.; some resident registration numbers in memo fields |
| Cause | Authentication bypass via an internal lookup tool vulnerability; lookups made with an existing account |
| Impact Scale | Large |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 8.11: From August 11 to September 3, an external attacker accessed the internal data lookup tool. [Reported]
- 9.4: The company found and blocked the vulnerability and the account the attacker created, but judged there was no leak based only on that account's lookup history. [Reported]
- 11.17: An additional review confirmed that the attacker had looked up personal data with an existing account, and the company reported to KISA. [Reported]
- 11.19: It posted an apology on its website. Information on seniors, guardians and care workers and some health information were included, and resident registration numbers, bank account numbers and passwords (e.g., building entrance codes) written in memo fields were also exposed. The total number of people is undisclosed. [Reported]

## 2. Attack Techniques

- The attacker bypassed authentication of the internal data lookup tool to gain access and created a separate account. [Reported] ([ZDNet Korea (지디넷코리아), Senior care company Caring leaks personal data (2026.11.20)](https://zdnet.co.kr/view?no=20261120163843))
- The actual personal data lookups were done not with the account the attacker created but with an existing account, so the first review (9.4) missed the leak. [Reported] ([ZDNet Korea, Senior care company Caring leaks personal data (2026.11.20)](https://zdnet.co.kr/view?no=20261120163843))
- The company patched the vulnerability, blocked the attacker's account and IP, and blocked external access to the lookup tool. [Reported] ([ZDNet Korea, Senior care company Caring leaks personal data (2026.11.20)](https://zdnet.co.kr/view?no=20261120163843))

## 3. Prevention Checkpoints

- **Internal lookup tools:** Take internal admin and lookup tools off external networks, put them behind SSO and MFA, and check for authentication bypass vulnerabilities.
- **Detection:** In breach investigations, review the lookup history and IPs of all accounts in the same period, not just the attacker's account.
- **Reducing damage:** Add input validation and masking so resident registration numbers and passwords are not stored in memo and free-text fields.

## References

- ZDNet Korea, Senior care company Caring leaks personal data (2026.11.20): https://zdnet.co.kr/view?no=20261120163843

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
