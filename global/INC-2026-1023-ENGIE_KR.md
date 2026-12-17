# [사고 기록] ENGIE (프랑스)

> 한 줄 요약: 프랑스 고객 연락처·계약 정보·계량점 번호. 영업 파트너사가 쓰는 외부 마케팅 도구에서 비정상 조회.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1023-ENGIE |
| 대상 | ENGIE (프랑스) |
| 구분 | 해외 |
| 발생일 | 미공개 |
| 공개일 | 10.23 |
| 유형 | 공급망 |
| 피해 | 프랑스 고객 연락처·계약 정보·계량점 번호 |
| 원인 | 영업 파트너사가 쓰는 외부 마케팅 도구에서 비정상 조회 |
| 피해 규모 | 작음 |
| 공격 비용 | 중간 |
| 최초 침투 경로 (공격자 관점) | 협력사·클라우드 경유 |
| 무너진 통제 (실무 관점) | 협력사·클라우드 접근 |
| ATT&CK 초기 침투 | T1199 Trusted Relationship (추정 매핑) |
| 근거 | [공식·보도] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- ENGIE가 영업 파트너사가 쓰는 외부 영업·마케팅 도구가 뚫려 프랑스 고객 데이터가 빠져나갔다고 고객에게 알렸습니다 [공식].
- 이름, 우편·이메일 주소, 전화, 계약 정보, 계량점(PDL) 번호가 들어 있고 은행 정보는 없다고 했습니다 [공식]. 인원은 미공개입니다.

## 2. 공격 기법

- ENGIE는 고객 발굴·영업용 제3자 도구로 범위가 한정되고 내부 IT 시스템은 안전하다고 밝혔습니다. [공식] ([SC Media, Engie confirms customer data breach via marketing platform (2026.10)](https://www.scworld.com/brief/engie-confirms-customer-data-breach-via-marketing-platform))
- 12월 보도는 파트너사와 연결된 개인 영업자가 정당한 접근 권한으로 ChatGPT를 써서 고객 레코드를 대량 추출했다고 전했지만, ENGIE는 이를 확인하지 않았습니다. [보도] ([Cyberattaque.org, ENGIE : un commercial soupçonné d'un vol massif de données avec ChatGPT (2026.12)](https://www.cyberattaque.org/engie-vol-massif-donnees-clients-chatgpt-swapp/))
- 침투 방법·취약점 종류는 공식 미공개입니다. 찾아본 곳: SC Media, Cyberattaque.org, 보안 매체 검색. [보도] ([SC Media, Engie confirms customer data breach via marketing platform (2026.10)](https://www.scworld.com/brief/engie-confirms-customer-data-breach-via-marketing-platform))

## 3. 재발 방지 점검 포인트

- **파트너 도구:** 영업 파트너 계정은 담당 지역·고객만 조회하게 묶고 조회량 한도를 둡니다.
- **이상 조회:** 넓은 지역의 고객을 짧은 시간에 훑는 계정을 탐지해 바로 막습니다.

## 참고 자료

- SC Media, Engie confirms customer data breach via marketing platform (2026.10.27): https://www.scworld.com/brief/engie-confirms-customer-data-breach-via-marketing-platform
- Cyberattaque.org, ENGIE : un commercial soupçonné d'un vol massif de données avec ChatGPT (2026.12.11): https://www.cyberattaque.org/engie-vol-massif-donnees-clients-chatgpt-swapp/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
