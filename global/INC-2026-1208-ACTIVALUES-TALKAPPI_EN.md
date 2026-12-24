# [Incident Record] ActiValues (hotel inquiry and booking forms talkappi, Toyoko Inn and others, Japan)

> Summary: Name, phone, email, address and inquiries at 629 facilities of 210 companies may have leaked. Access control flaw in the function showing submitted forms.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1208-ACTIVALUES-TALKAPPI |
| Target | ActiValues (hotel inquiry and booking forms talkappi, Toyoko Inn and others, Japan) |
| Category | Overseas |
| Occurred | 12.5 |
| Disclosed | 12.8 |
| Type | Access control flaw on result page |
| Damage | Name, phone, email, address and inquiries at 629 facilities of 210 companies may have leaked |
| Cause | Access control flaw in the function showing submitted forms |
| Impact Scale | Large |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-25 |

## 1. Incident Overview

- 12.5 07:35–09:19: The function showing submitted forms was accessed. The flaw was fixed the same day. [Official]
- 12.8: A notice was posted. As of the 12.23 update, no acquisition by a third party was confirmed. [Official]
- Knock-on damage: Toyoko Inn (4.13–12.5, Korean notice), Mampei Hotel (1,282 forms incl. food allergies), Seibu Prince Hotels and others. [Official/Reported]
- At Toyoko Inn it covers guests who changed check-in times, reported payment errors or used foreign-language inquiries. Korean travelers may be included. [Reported]

## 2. Attack Techniques

- The function showing submitted forms lacked a check limiting it to the right user. No server was broken into. [Official] ([ActiValues notice (2026.12.8, updated 12.23, Japanese)](https://activalues.com/articles/news/personal-information-incident-202612-01))
- Monitoring caught a surge at 08:21, and it was blocked at 09:19. [Official] ([ActiValues notice (2026.12.8, updated 12.23, Japanese)](https://activalues.com/articles/news/personal-information-incident-202612-01))
- Where we looked: ActiValues, Mampei Hotel and Prince Hotels notices, Dailysecu.

## 3. Prevention Checkpoints

- **Result links:** Use unguessable one-time tokens with an expiry.
- **Form SaaS customers:** Ask how data is separated per customer and how long it is kept.
- **Guests:** Warn them about repayment requests that quote real inquiries.

## References

- ActiValues notice (2026.12.8, updated 12.23, Japanese): https://activalues.com/articles/news/personal-information-incident-202612-01
- Dailysecu, Vendor system of Toyoko Inn hacked (2026.12.24): https://www.dailysecu.com/news/articleView.html?idxno=210489
- Mampei Hotel notice (2026.12.12, Japanese): https://www.mampei.co.jp/news/1650/
- Seibu Prince Hotels notice on talkappi access (2026.12, Japanese): https://www.princehotels.co.jp/file.jsp?id=531397

---
Source: 2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec), Chapter 5, Appendix C
