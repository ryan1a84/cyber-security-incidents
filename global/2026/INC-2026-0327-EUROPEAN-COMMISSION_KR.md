# [사고 기록] 유럽연합 집행위원회 Europa 호스팅 (EU·벨기에)

> 한 줄 요약: EU 웹 호스팅 AWS에서 약 340GB 반출, 기관 최대 71곳. Trivy 공급망 공격으로 털린 관리 권한 키가 출발점.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0327-EUROPEAN-COMMISSION |
| 대상 | 유럽연합 집행위원회 Europa 호스팅 (EU·벨기에) |
| 구분 | 해외 |
| 발생일 | 3.10 |
| 공개일 | 3.27 |
| 유형 | 정보 유출 |
| 피해 | AWS 환경에서 약 340GB 반출, EU 기관 최대 71곳 영향 |
| 원인 | Trivy 공급망 공격으로 탈취된 AWS API 키 사용 |
| 피해 규모 | 큼 |
| 공격 비용 | 중간 |
| 최초 침투 경로 (공격자 관점) | 계정·키 사용 |
| 무너진 통제 (실무 관점) | 계정·키·세션 |
| ATT&CK 초기 침투 | T1078 Valid Accounts (추정) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 유럽연합 집행위원회가 3월 27일 Amazon 클라우드 환경 침해를 공개했습니다 [공식].
- CERT-EU는 TeamPCP 소행으로 보고, Europa 웹 호스팅을 쓰는 내부 고객 42곳과 다른 EU 기관 29곳 이상이 영향권이라고 밝혔습니다 [공식].
- ShinyHunters가 3월 28일 자료를 공개했습니다 [보도].

## 2. 공격 기법

- 공격자는 Trivy 공급망 공격으로 탈취한, 다른 AWS 계정까지 관리할 수 있는 AWS API 키를 썼습니다. [공식] ([BleepingComputer, CERT-EU: European Commission hack exposes data of 30 EU entities (2026.4)](https://www.bleepingcomputer.com/news/security/cert-eu-european-commission-hack-exposes-data-of-30-eu-entities/))
- TruffleHog로 추가 비밀값을 찾고, 기존 사용자에 새 액세스 키를 붙여 탐지를 피했습니다. [공식] ([BleepingComputer, CERT-EU: European Commission hack exposes data of 30 EU entities (2026.4)](https://www.bleepingcomputer.com/news/security/cert-eu-european-commission-hack-exposes-data-of-30-eu-entities/))
- 보안관제센터는 3월 24일에야 알아챘고, 이름·이메일·메일 본문이 담긴 파일 수만 개가 반출됐습니다. [공식] ([BleepingComputer, CERT-EU: European Commission hack exposes data of 30 EU entities (2026.4)](https://www.bleepingcomputer.com/news/security/cert-eu-european-commission-hack-exposes-data-of-30-eu-entities/))
- 침투 시점은 3월 10일로 보도됐지만 '침투 5일 뒤 탐지'라는 서술과 어긋나 정확한 날짜는 불확실합니다. [추정] ([BleepingComputer, CERT-EU: European Commission hack exposes data of 30 EU entities (2026.4)](https://www.bleepingcomputer.com/news/security/cert-eu-european-commission-hack-exposes-data-of-30-eu-entities/))

## 3. 재발 방지 점검 포인트

- **CI 비밀값:** 보안 스캐너 같은 외부 도구가 도는 파이프라인엔 넓은 권한의 클라우드 키를 두지 않고, 단기 자격증명(OIDC)으로 바꿉니다.
- **키 생성 탐지:** 기존 사용자에 새 액세스 키가 붙는 이벤트를 즉시 경보로 올립니다.
- **공급망 사고 대응:** 쓰던 도구가 오염됐다는 공지가 나오면 그 도구가 닿은 비밀값을 모두 교체합니다.

## 참고 자료

- BleepingComputer, CERT-EU: European Commission hack exposes data of 30 EU entities (2026.4.3): https://www.bleepingcomputer.com/news/security/cert-eu-european-commission-hack-exposes-data-of-30-eu-entities/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
