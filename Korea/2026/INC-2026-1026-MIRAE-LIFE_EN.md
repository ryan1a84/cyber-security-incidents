# [Incident Record] Mirae Asset Life Insurance (미래에셋생명)

> Summary: Some customers' personal credit information; affected parties and scale undisclosed. Intrusion into parts of the customer subscription system and website; attack method undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1026-MIRAE-LIFE |
| Target | Mirae Asset Life Insurance |
| Category | Domestic |
| Occurred | Undisclosed |
| Disclosed | 10.26 |
| Type | Web service intrusion |
| Damage | Some customers' personal credit information; affected parties and scale undisclosed |
| Cause | Intrusion into parts of the customer subscription system and website; attack method undisclosed |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-15 |

## 1. Incident Overview

- Intrusion into parts of the customer subscription system and website; attack method undisclosed
- 10.25 afternoon: anomalies detected in some systems; emergency response activated [Reported]
- 10.26 early morning: leak confirmed through analysis with an external specialist organization; website notice the same day [Reported]
- Attack IPs blocked, website temporarily suspended, reported to the Financial Security Institute [Reported]

## 2. Attack Techniques

- National Assembly materials confirmed the hack occurred on October 24. [Reported] ([Economist (이코노미스트), Mirae Asset Life 10,000, Gopax 2,000… data leak scale grows (2026.11.18)](https://economist.co.kr/article/view/ecn202611180016))
- The number affected grew to 10,418 and included resident registration numbers and account information. [Reported] ([Economist, Mirae Asset Life 10,000, Gopax 2,000… data leak scale grows (2026.11.18)](https://economist.co.kr/article/view/ecn202611180016))
- The FSS on-site inspection reportedly found signs of violations of the Electronic Financial Transactions Act and the Credit Information Act. [Reported] ([Economist, Mirae Asset Life 10,000, Gopax 2,000… data leak scale grows (2026.11.18)](https://economist.co.kr/article/view/ecn202611180016))
- Anomalies were found in the website and subscription system on October 25. [Reported] ([Economist, 'First hack in the insurance industry' Mirae Asset Life… security management and internal controls put to the test (2026.11.6)](https://economist.co.kr/article/view/ecn202611040020))

## 3. Prevention Checkpoints

- **Cause undisclosed:** First review the externally exposed functions of the subscription system and website.
- **Resident registration numbers:** Reduce the retention scope of resident registration numbers and account information left in the subscription system.

## References

- SBS Biz, Mirae Asset Life suffers insurance sector's first hack… customer credit information leak confirmed (2026.10.26): https://biz.sbs.co.kr/amp/article/20000342168
- BizWatch (비즈워치), Mirae Asset Life personal data leak… first case for an insurer (2026.10.26): https://news.bizwatch.co.kr/article/finance/2026/10/26/0033/
- Economist, Mirae Asset Life 10,000, Gopax 2,000… data leak scale grows (2026.11.18): https://economist.co.kr/article/view/ecn202611180016
- Economist, 'First hack in the insurance industry' Mirae Asset Life… security management and internal controls put to the test (2026.11.6): https://economist.co.kr/article/view/ecn202611040020

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2, 3.8, 4.5
