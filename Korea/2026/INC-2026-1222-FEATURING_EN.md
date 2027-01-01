# [Incident Record] Featuring (피처링) (influencer marketing platform)

> Summary: Inquiry contacts, trade documents, quotes and payout records; scale undisclosed. Abnormal access suspected to use AI; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1222-FEATURING |
| Target | Featuring (피처링) (influencer marketing platform) |
| Category | Domestic |
| Occurred | 12.19–12.20 |
| Disclosed | 12.22 |
| Type | Unauthorized access |
| Damage | Inquiry contacts, trade documents, quotes and payout records; scale undisclosed |
| Cause | Abnormal access suspected to use AI; path undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Undisclosed (path undisclosed) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-24 |

## 1. Incident Overview

- 12.19: Abnormal access began about 10:54 p.m. The company noticed about 12:33 a.m. on 12.20 and began blocking about 12:42 a.m. [Official]
- 12.22: A notice was posted. Names, resident numbers and account numbers were masked; no leak of passwords or the member DB was confirmed. [Official]

## 2. Attack Techniques

- The company described abnormal access suspected to use AI. It gave no flaw or path. [Official] ([Featuring notice on the leak and breach (2026.12.22)](https://docs.channel.io/featuring_guide/ko/articles/%ED%94%BC%EC%B2%98%EB%A7%81-%EA%B0%9C%EC%9D%B8%EC%A0%95%EB%B3%B4-%EC%9C%A0%EC%B6%9C-%EB%B0%8F-%EC%B9%A8%ED%95%B4%EC%82%AC%EA%B3%A0-%EB%B0%9C%EC%83%9D-%EC%95%88%EB%82%B4-509a8d56))
- The intrusion method and flaw type are undisclosed. [Official] ([Featuring notice on the leak and breach (2026.12.22)](https://docs.channel.io/featuring_guide/ko/articles/%ED%94%BC%EC%B2%98%EB%A7%81-%EA%B0%9C%EC%9D%B8%EC%A0%95%EB%B3%B4-%EC%9C%A0%EC%B6%9C-%EB%B0%8F-%EC%B9%A8%ED%95%B4%EC%82%AC%EA%B3%A0-%EB%B0%9C%EC%83%9D-%EC%95%88%EB%82%B4-509a8d56))
- Where we looked: Featuring notice on the leak and breach, NBNTV (내외경제TV) report.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Take internal admin systems off the internet and restrict source IPs.
- **Attachments:** Keep trade document images encrypted in separate storage with a retention limit.

## References

- Featuring notice on the leak and breach (2026.12.22): https://docs.channel.io/featuring_guide/ko/articles/%ED%94%BC%EC%B2%98%EB%A7%81-%EA%B0%9C%EC%9D%B8%EC%A0%95%EB%B3%B4-%EC%9C%A0%EC%B6%9C-%EB%B0%8F-%EC%B9%A8%ED%95%B4%EC%82%AC%EA%B3%A0-%EB%B0%9C%EC%83%9D-%EC%95%88%EB%82%B4-509a8d56
- NBNTV (내외경제TV) report (2026.12.23): https://www.nbntv.co.kr/news/articleView.html?idxno=4029613

---
Source: 2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec), Chapter 2
