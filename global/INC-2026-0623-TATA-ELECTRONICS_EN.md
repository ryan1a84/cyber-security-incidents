# [Incident Record] Tata Electronics (India)

> Summary: Breach of some systems confirmed; World Leaks claims to have published 630 GB. Apple and Tesla supplier; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0623-TATA-ELECTRONICS |
| Target | Tata Electronics (India) |
| Category | Overseas |
| Occurred |  |
| Disclosed | 6.23 |
| Type | Data leak |
| Damage | Breach of some systems, claimed publication of 630 GB |
| Cause | Intrusion path undisclosed, signs of a monetary demand |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- India's Tata Electronics, which makes Apple iPhones and Tesla components, confirmed a breach of some systems [Official].
- World Leaks claimed to have posted more than 200,000 files, 630 GB, on the dark web; Reuters could not verify the claim [Claimed].
- The company said business operations were not affected. Because customers' design data leaks from a supplier, the supply chain ripple effect is large [Inferred].

## 2. Attack Techniques

- Tata Electronics said it "identified a cybersecurity incident in some systems a few weeks ago and immediately activated response procedures". [Official] ([Insurance Journal (Reuters), India's Tata Electronics hit by cyber breach claiming to expose Apple, Tesla IP secrets (2026.6)](https://www.insurancejournal.com/news/international/2026/06/23/874942.htm))
- One researcher said the data had been downloadable on the dark web since at least June 10. [Reported] ([Insurance Journal (Reuters), India's Tata Electronics hit by cyber breach claiming to expose Apple, Tesla IP secrets (2026.6)](https://www.insurancejournal.com/news/international/2026/06/23/874942.htm))
- A source said there was a ransom demand, but the company did not respond. [Reported] ([Insurance Journal (Reuters), India's Tata Electronics hit by cyber breach claiming to expose Apple, Tesla IP secrets (2026.6)](https://www.insurancejournal.com/news/international/2026/06/23/874942.htm))
- The intrusion method and vulnerability type are undisclosed.
- Where we looked: Reuters (reprinted by Insurance Journal), CNBC (could not access), cm-alliance June roundup.

## 3. Prevention Checkpoints

- **Cause undisclosed:** First check external access paths and accounts for file servers and PLM where customers' design data is collected.
- **Bulk exfiltration detection:** Set separate DLP/firewall alerts for external transfers on the scale of hundreds of GB.

## References

- Insurance Journal (Reuters), India's Tata Electronics hit by cyber breach claiming to expose Apple, Tesla IP secrets (2026.6.23): https://www.insurancejournal.com/news/international/2026/06/23/874942.htm

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
