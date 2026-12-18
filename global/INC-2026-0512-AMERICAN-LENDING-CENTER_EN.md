# [Incident Record] American Lending Center (아메리칸 렌딩 센터) (small business lender, US)

> Summary: Leak notice sent to 123,158 people over Social Security numbers. Internal network taken over with ransomware; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0512-AMERICAN-LENDING-CENTER |
| Target | American Lending Center (small business lender, US) |
| Category | Overseas |
| Occurred | 2025.7 |
| Disclosed | 5.12 |
| Type | Ransomware |
| Damage | Names, Social Security numbers and dates of birth of 123,158 people |
| Cause | Internal network taken over with ransomware; path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- California small business lender American Lending Center sent leak notices to 123,158 people around May 12 [Official]. It said the cause was a ransomware attack in July 2025 [Official].

## 2. Attack Techniques

- The notice stated that in July 2025 the attacker took over the internal network and executed ransomware. [Official] ([Comparitech, American Lending Center notifies 123,000 people of data breach that leaked SSNs (2026.05)](https://www.comparitech.com/news/american-lending-center-notifies-123000-people-of-data-breach-that-leaked-ssns/))
- The leaked items include names, Social Security numbers and dates of birth. [Official] ([Comparitech, American Lending Center notifies 123,000 people of data breach that leaked SSNs (2026.05)](https://www.comparitech.com/news/american-lending-center-notifies-123000-people-of-data-breach-that-leaked-ssns/))
- No ransomware group has claimed responsibility, and whether a ransom was paid is not known. [Reported] ([Comparitech, American Lending Center notifies 123,000 people of data breach that leaked SSNs (2026.05)](https://www.comparitech.com/news/american-lending-center-notifies-123000-people-of-data-breach-that-leaked-ssns/))
- The intrusion method and vulnerability type are undisclosed.
- Where we looked: Comparitech (citing the notice filed with the Maine Attorney General), CM Alliance May roundup.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by checking VPN and remote access devices and admin accounts.
- **Late notification:** It took 10 months from the attack to notification. Define the leak scope analysis procedure and deadlines in advance.

## References

- Comparitech, American Lending Center notifies 123,000 people of data breach that leaked SSNs (2026.05.12): https://www.comparitech.com/news/american-lending-center-notifies-123000-people-of-data-breach-that-leaked-ssns/
- CM Alliance, Biggest Cyber Attacks, Data Breaches & Ransomware Attacks of May 2026 (2026.06): https://cm-alliance.com/cybersecurity-blog/biggest-cyber-attacks-data-breaches-ransomware-attacks-of-may-2026

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
