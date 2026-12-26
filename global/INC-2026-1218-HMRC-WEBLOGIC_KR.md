# [사고 기록] 영국 국세청(HMRC, 고객 접촉 기록, 영국)

> 한 줄 요약: 이름·주소·문의 이력 850만 건. 경고받고도 안 고친 WebLogic 취약점(CVE-2017-10271).

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1218-HMRC-WEBLOGIC |
| 대상 | 영국 국세청(HMRC, 고객 접촉 기록, 영국) |
| 구분 | 해외 |
| 발생일 | 2023.9.1~10.25 |
| 공개일 | 12.18 |
| 유형 | 정보 유출 |
| 피해 | 이름·주소·문의 이력 850만 건 |
| 원인 | 경고받고도 안 고친 WebLogic 취약점(CVE-2017-10271) |
| 피해 규모 | 큼 |
| 공격 비용 | 낮음 |
| 최초 침투 경로 (공격자 관점) | 웹·API 직접 공략 |
| 무너진 통제 (실무 관점) | 패치 |
| ATT&CK 초기 침투 | T1190 Exploit Public-Facing Application (추정 매핑) |
| 근거 | [공식·보도] |
| 기록 기준일 | 2026-12-27 |

## 1. 사건 개요

- 2023년 말 외부인이 구형 데이터센터의 고객 접촉 기록 850만 건에 접근했습니다. 2026.12.18 개인정보 감독기관의 공식 질책 발표로 처음 공개됐습니다. [공식]
- 유출 항목은 이름·주소·문의 시점이며, 세금 계정에는 접근하지 못했다고 밝혔습니다. [공식]
- HMRC는 스스로 알아채지 못했고 2024.1 국가사이버보안센터(NCSC)의 통보로 알았습니다. 당사자에게 개별 통지는 하지 않기로 했습니다. [보도]

## 2. 공격 기법

- 공격자는 2017년에 공개된 Oracle WebLogic 취약점 CVE-2017-10271을 악용했습니다. [보도] ([The Next Web, HMRC denies cover-up after hackers took 8.5 million people's records (2026.12)](https://thenextweb.com/news/hmrc-hack-8-5-million-records-unpatched-flaw-jenrick-cover-up))
- 2023.3 외부에서 취약한 서버라고 알렸지만, 데이터센터를 옮길 계획이라는 이유로 위험을 감수하기로 했습니다. [보도] ([The Next Web, HMRC denies cover-up after hackers took 8.5 million people's records (2026.12)](https://thenextweb.com/news/hmrc-hack-8-5-million-records-unpatched-flaw-jenrick-cover-up))
- 2023.9.1부터 10.25까지 여러 차례 자료를 빼냈습니다. [보도] ([The Next Web, HMRC denies cover-up after hackers took 8.5 million people's records (2026.12)](https://thenextweb.com/news/hmrc-hack-8-5-million-records-unpatched-flaw-jenrick-cover-up))
- 찾아본 곳: HMRC 답변서, The Next Web.

## 3. 재발 방지 점검 포인트

- **구형 시스템 정리:** 이전·폐기 예정이라고 패치를 미루지 말고, 남아 있는 동안은 외부 접속을 끊고 점검 대상에 넣습니다.
- **외부 노출 시스템 패치:** 인터넷에 열린 서버는 공개된 취약점 패치를 며칠 안에 끝내고, 못 하면 접속을 막습니다.
- **통지 기준:** 기관이 위험을 낮게 봤더라도 수백만 건 유출은 당사자에게 직접 알리는 기준을 둡니다.

## 참고 자료

- HMRC, HMRC's response to the Information Commission report on a 2023 data incident (2026.12.18): https://www.gov.uk/government/publications/hmrcs-response-to-the-information-commission-report/hmrcs-response-to-the-information-commission-report-on-a-2023-data-incident
- The Next Web, HMRC denies cover-up after hackers took 8.5 million people's records (2026.12.22): https://thenextweb.com/news/hmrc-hack-8-5-million-records-unpatched-flaw-jenrick-cover-up

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
