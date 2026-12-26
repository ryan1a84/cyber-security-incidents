# [사고 기록] Énergir (도시가스, 퀘벡주, 캐나다)

> 한 줄 요약: 고객 계정 약 10만 개 연락처·사용량·청구 내역 노출. 온라인 고객 포털 무단 접근, 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1217-ENERGIR |
| 대상 | Énergir (도시가스, 퀘벡주, 캐나다) |
| 구분 | 해외 |
| 발생일 | 12.3 탐지 |
| 공개일 | 12.17 |
| 유형 | 정보 유출 |
| 피해 | 고객 계정 약 10만 개 연락처·사용량·청구 내역 노출 |
| 원인 | 온라인 고객 포털 무단 접근, 경로 미공개 |
| 피해 규모 | 큼 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 웹·API 직접 공략 (추정) |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | T1190 Exploit Public-Facing Application (추정 매핑) |
| 근거 | [보도] |
| 기록 기준일 | 2026-12-27 |

## 1. 사건 개요

- 퀘벡의 도시가스 회사 Énergir는 12월 17일 가정·기업 고객 계정 약 10만 개의 정보가 노출됐다고 발표했습니다. 12월 3일 온라인 포털에서 의심 활동을 발견하고 해당 포털을 닫았습니다. [보도]
- 이름, 주소, 이메일, 전화번호, 계약번호, 가스 사용량, 청구·납부 금액이 포함됩니다. 비밀번호와 민감한 은행 정보는 침해되지 않았다고 했습니다. [보도]
- 고객 포털은 일부 기능만 열렸고, 회사는 피싱과 사칭, 납부금 가로채기를 주의하라고 안내했습니다. [보도]

## 2. 공격 기법

- 침입자는 고객 포털(Espace client)을 포함한 온라인 포털로 고객 계정에 접근했고 약 두 시간 머물렀습니다. [보도] ([CybersecurityNews.ca, Énergir says intruders reached personal data on 100,000 Quebec gas customer accounts (2026.12)](https://cybersecuritynews.ca/news/energir-says-intruders-reached-personal-data-100000-quebec-gas-customer-accounts))
- 침투 방법·취약점 종류는 미공개입니다. [보도] ([La Presse Canadienne(Noovo Info), Cyberattaque: environ 100 000 clients d'Énergir touchés (2026.12)](https://www.noovo.info/nouvelles/societe/article/cyberattaque-environ-100-000-clients-denergir-touches/))
- 찾아본 곳: La Presse Canadienne(Noovo Info), CybersecurityNews.ca.

## 3. 재발 방지 점검 포인트

- **포털 대량 조회 차단:** 고객 포털에서 짧은 시간에 많은 계정이 조회되면 자동으로 막고 계정마다 조회 권한을 확인합니다.
- **원인 미공개:** 침입 방식이 확인되기 전까지 닫은 포털은 인증·권한 점검을 마친 기능부터 엽니다.

## 참고 자료

- La Presse Canadienne(Noovo Info), Cyberattaque: environ 100 000 clients d'Énergir touchés (2026.12.17): https://www.noovo.info/nouvelles/societe/article/cyberattaque-environ-100-000-clients-denergir-touches/
- CybersecurityNews.ca, Énergir says intruders reached personal data on 100,000 Quebec gas customer accounts (2026.12.17): https://cybersecuritynews.ca/news/energir-says-intruders-reached-personal-data-100000-quebec-gas-customer-accounts

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
