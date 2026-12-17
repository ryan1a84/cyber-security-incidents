# [사고 기록] Flight Centre (여행, 호주)

> 한 줄 요약: 고객 이름 약 50만 건(CEO 추산), 일부 여권 정보. 해외 숙박 예약 위탁 시스템 무단 접근, 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1126-FLIGHT-CENTRE |
| 대상 | Flight Centre (여행, 호주) |
| 구분 | 해외 |
| 발생일 | 미공개 |
| 공개일 | 11.26 |
| 유형 | 공급망 |
| 피해 | 고객 이름 약 50만 건(CEO 추산), 일부 여권 정보 |
| 원인 | 해외 숙박 예약 위탁 시스템 무단 접근, 경로 미공개 |
| 피해 규모 | 큼 |
| 공격 비용 | 중간 |
| 최초 침투 경로 (공격자 관점) | 협력사·클라우드 경유 |
| 무너진 통제 (실무 관점) | 협력사·클라우드 접근 (추정) |
| ATT&CK 초기 침투 | T1199 (추정) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 11월 26일 호주증권거래소(ASX) 공시로 제3자 숙박 예약 시스템의 의심스러운 활동을 알렸습니다 [공식].
- CEO는 고객 이름 약 50만 건이 노출된 것으로 추산했습니다. 아주 일부엔 여권 정보·이메일·전화번호·생년월일, 드물게 건강·이동 보조 정보도 들어 있습니다 [보도].
- 예약 시스템은 Flight Centre·Travel Associates·Cruiseabout와 일부 독립 여행사가 함께 쓰는 해외 업체 것이며 업체명은 공개되지 않았습니다 [보도].

## 2. 공격 기법

- 침해는 자사 시스템이 아닌 숙박 예약 위탁 업체 시스템에서 일어났습니다. [공식] ([Cyber Daily, Hacked: Flight Centre Travel Group discloses data breach (2026.11.26)](https://cyberdaily.au/security/14501-hacked-flight-centre-travel-group-discloses-data-breach-significant-number-of-customers-impacted))
- 침투 방법과 공격자는 확인되지 않았고 Mandiant가 조사를 돕고 있습니다. [보도] ([Cyber Daily, Hacked: Flight Centre Travel Group discloses data breach (2026.11.26)](https://cyberdaily.au/security/14501-hacked-flight-centre-travel-group-discloses-data-breach-significant-number-of-customers-impacted))
- 카드·계좌 등 결제 정보 접근은 확인되지 않았습니다. [보도] ([eSecurity Planet, Flight Centre Data Breach: 500K Names Exposed, Passport Details at Risk (2026.11.26)](https://www.esecurityplanet.com/data-breach/news-flight-centre-data-breach-apac-australia/))
- 찾아본 곳: Cyber Daily, eSecurity Planet, ChannelNews 보도(ASX 공시 기준).

## 3. 재발 방지 점검 포인트

- **위탁 예약 시스템:** 위탁 업체가 들고 있는 자사 고객 데이터 범위와 보관 기간을 줄입니다. (추정 경로 기준)
- **위탁사 로그:** 위탁 업체에서 자사 고객 레코드 조회·추출 기록을 받아 이상을 봅니다.
- **여권 정보:** 예약이 끝난 뒤 여권 번호를 위탁 시스템에 남기지 않습니다.

## 참고 자료

- Cyber Daily, Hacked: Flight Centre Travel Group discloses data breach (2026.11.26): https://cyberdaily.au/security/14501-hacked-flight-centre-travel-group-discloses-data-breach-significant-number-of-customers-impacted
- eSecurity Planet, Flight Centre Data Breach: 500K Names Exposed, Passport Details at Risk (2026.11.26): https://www.esecurityplanet.com/data-breach/news-flight-centre-data-breach-apac-australia/
- ChannelNews, Flight Centre Data Breach Puts Millions Of Customer Records At Risk (2026.11.27): https://www.channelnews.com.au/flight-centre-data-breach-puts-millions-of-customer-records-at-risk/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
