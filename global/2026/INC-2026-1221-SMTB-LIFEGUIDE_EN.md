# [Incident Record] Sumitomo Mitsui Trust Bank (Life Guide, Japan)

> Summary: ~3.6 million pension and ~170,000 savings records possibly leaked. Unauthorized access to customer guide service and related systems, path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1221-SMTB-LIFEGUIDE |
| Target | Sumitomo Mitsui Trust Bank (Life Guide, Japan) |
| Category | Overseas |
| Occurred | 12.18 detected |
| Disclosed | 12.21 |
| Type | Data leak |
| Damage | ~3.6 million pension and ~170,000 savings records possibly leaked |
| Cause | Unauthorized access to customer guide service and related systems, path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- The bank detected the access to Life Guide on December 18 and isolated it, confirmed signs of viewing on the 19th and announced it on the 21st. [Reported]
- It covers names, birth dates and basic pension numbers in about 3.6 million pension records, about 210,000 of which include benefit amounts and account numbers. [Reported]
- Of about 170,000 savings applications, cash card PINs may have been viewed for 850. [Reported]

## 2. Attack Techniques

- The affected service guides customers and does not manage fund transfers, and no harm to pension assets has been confirmed. [Reported] ([ITmedia, up to 3.77 million customer records may have leaked at Sumitomo Mitsui Trust Bank (Japanese) (2026.12)](https://www.itmedia.co.jp/news/article/2612/21/2000004263/))
- The intrusion method and vulnerability type are undisclosed. [Reported] ([ITmedia, up to 3.77 million customer records may have leaked at Sumitomo Mitsui Trust Bank (Japanese) (2026.12)](https://www.itmedia.co.jp/news/article/2612/21/2000004263/))
- Where we looked: ITmedia, Security NEXT.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Until the path is known, cut the fields a guidance website can look up to the minimum.
- **PIN storage:** Do not keep cash card PINs in application systems. Pass them only to dedicated security hardware.

## References

- ITmedia, up to 3.77 million customer records may have leaked at Sumitomo Mitsui Trust Bank (Japanese) (2026.12.21): https://www.itmedia.co.jp/news/article/2612/21/2000004263/
- Security NEXT, Pension guide system data may have leaked, Sumitomo Mitsui Trust Bank (2026.12.22): https://www.security-next.com/194537

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
