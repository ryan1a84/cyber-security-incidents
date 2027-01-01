# [사고 기록] Vimo (GetInsured, 주 정부 건강보험 거래소 플랫폼, 미국)

> 한 줄 요약: 9개 주 건강보험 거래소 중단, 2개 주 10만여 명 정보 접근. 위탁 플랫폼 무단 접근, 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1210-VIMO-GETINSURED |
| 대상 | Vimo (GetInsured, 주 정부 건강보험 거래소 플랫폼, 미국) |
| 구분 | 해외 |
| 발생일 | 12.10 |
| 공개일 | 12.10 |
| 유형 | 정보 유출 |
| 피해 | 9개 주 건강보험 거래소 중단, 2개 주 10만여 명 정보 접근 |
| 원인 | 위탁 플랫폼 무단 접근, 경로 미공개 |
| 피해 규모 | 큼 |
| 공격 비용 | 중간 |
| 최초 침투 경로 (공격자 관점) | 협력사·클라우드 경유 |
| 무너진 통제 (실무 관점) | 협력사·클라우드 접근 |
| ATT&CK 초기 침투 | T1199 Trusted Relationship (추정 매핑) |
| 근거 | [보도] |
| 기록 기준일 | 2026-12-27 |

## 1. 사건 개요

- 여러 주의 건강보험 거래소를 운영하는 Vimo에서 12월 10일께 사이버 사고가 나 펜실베이니아, 조지아, 네바다, 버지니아, 오리건, 일리노이, 미네소타, 뉴저지, 뉴멕시코 등 9개 주 가입 사이트가 멈췄습니다. 지금은 모두 복구됐습니다. [보도]
- 일리노이는 12월 16일 6만 3,126명, 네바다는 12월 17일 약 4만 1,000명의 정보에 제3자가 접근했다고 밝혔습니다. 일리노이는 12월 11일에는 피해가 없다고 했습니다. [보도]
- Vimo는 나머지 7개 주는 영향이 없어 보이지만 확인 중이라고 했습니다. 두 주는 가입 기한을 연장했습니다. [보도]

## 2. 공격 기법

- 침투 방법·취약점 종류는 미공개입니다. [보도] ([Becker's Hospital Review, Illinois, Nevada hit with data breach during multistate ACA exchange outage (2026.12)](https://www.beckershospitalreview.com/healthcare-information-technology/cybersecurity/illinois-hit-with-data-breach-during-multistate-aca-exchange-outage/))
- 찾아본 곳: Becker's Hospital Review.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 한 업체에 여러 주의 가입자 정보가 모이므로 주별로 데이터베이스와 접근 권한을 나눴는지 확인합니다.
- **성급한 부인 금지:** 로그 확인이 끝나기 전에는 피해가 없다고 발표하지 않고 조사 중이라고 알립니다.

## 참고 자료

- Becker's Hospital Review, Illinois, Nevada hit with data breach during multistate ACA exchange outage (2026.12.18): https://www.beckershospitalreview.com/healthcare-information-technology/cybersecurity/illinois-hit-with-data-breach-during-multistate-aca-exchange-outage/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
