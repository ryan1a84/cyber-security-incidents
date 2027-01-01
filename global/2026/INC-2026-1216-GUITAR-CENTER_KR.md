# [사고 기록] Guitar Center (악기 유통, 미국)

> 한 줄 요약: 437만 2,397명 카드번호·유효기간·이름·주소·연락처. 레거시 앱에 박힌 API 키와 공개 레거시 서버 취약점 악용.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1216-GUITAR-CENTER |
| 대상 | Guitar Center (악기 유통, 미국) |
| 구분 | 해외 |
| 발생일 | 11.27 |
| 공개일 | 12.16 |
| 유형 | 정보 유출 |
| 피해 | 437만 2,397명 카드번호·유효기간·이름·주소·연락처 |
| 원인 | 레거시 앱에 박힌 API 키와 공개 레거시 서버 취약점 악용 |
| 피해 규모 | 큼 |
| 공격 비용 | 낮음 |
| 최초 침투 경로 (공격자 관점) | 웹·API 직접 공략 |
| 무너진 통제 (실무 관점) | 자산·데이터 |
| ATT&CK 초기 침투 | T1190 Exploit Public-Facing Application (추정 매핑) |
| 근거 | [보도] |
| 기록 기준일 | 2026-12-27 |

## 1. 사건 개요

- 블랙프라이데이인 11월 27일 온라인몰 시스템이 공격받아 2015년부터 쌓인 온라인 주문의 카드 정보가 유출됐습니다. 회사는 12월 16일 오리건주에 437만 2,397명으로 신고했습니다. [보도]
- 카드 보안코드(CVC)는 포함되지 않았고, 아이오와주 피해자의 약 87%는 이미 만료된 카드만 있었습니다. [보도]
- 회사는 취약한 프록시 서버와 쓰지 않는 레거시 구성요소를 내리고 자격증명을 교체했으며, FBI와 카드사에 알렸습니다. [보도]

## 2. 공격 기법

- 레거시 클라우드 앱에 박혀 있던 API 키로 내부 검색 구성요소에 접근했습니다. [보도] ([The Record, Guitar Center says 4.3 million had payment card info stolen during Black Friday breach (2026.12)](https://therecord.media/guitar-center-says-credit-cards-stolen-data-breach))
- 외부에 공개된 레거시 서버의 취약점을 악용해 내부 온라인몰 거래 DB에 들어가 데이터를 빼냈습니다. [보도] ([The Record, Guitar Center says 4.3 million had payment card info stolen during Black Friday breach (2026.12)](https://therecord.media/guitar-center-says-credit-cards-stolen-data-breach))
- 카드번호를 푸는 암호화 키까지 확보해 저장된 카드번호가 노출됐습니다. 취약점 번호는 공개되지 않았습니다. [보도] ([The Record, Guitar Center says 4.3 million had payment card info stolen during Black Friday breach (2026.12)](https://therecord.media/guitar-center-says-credit-cards-stolen-data-breach))
- 찾아본 곳: The Record, SecurityWeek.

## 3. 재발 방지 점검 포인트

- **레거시 자산 정리:** 쓰지 않는 클라우드 앱과 프록시 서버를 찾아 내리고, 코드에 박힌 API 키를 폐기합니다.
- **카드정보 보관 기한:** 끝난 주문의 카드번호는 보관 기한을 정해 지우고 토큰으로 대체합니다.
- **암호화 키 분리:** 카드 암호화 키를 거래 DB와 다른 KMS·HSM에 두고 복호화 호출을 감시합니다.

## 참고 자료

- The Record, Guitar Center says 4.3 million had payment card info stolen during Black Friday breach (2026.12.22): https://therecord.media/guitar-center-says-credit-cards-stolen-data-breach
- SecurityWeek, Guitar Center Data Breach Hits Nearly 4.4 Million People (2026.12.21): https://www.securityweek.com/guitar-center-data-breach-hits-nearly-4-4-million-people/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
