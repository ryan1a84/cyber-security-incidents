# [사고 기록] AG Insurance (벨기에)

> 한 줄 요약: 고객 데이터 유출 가능성(일부 계좌·국가등록번호). 보조 클라우드 시스템 사고, 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1208-AG-INSURANCE |
| 대상 | AG Insurance (벨기에) |
| 구분 | 해외 |
| 발생일 | 미공개 |
| 공개일 | 12.8 |
| 유형 | 정보 유출 |
| 피해 | 고객 데이터 유출 가능성(일부 계좌·국가등록번호) |
| 원인 | 보조 클라우드 시스템 사고, 경로 미공개 |
| 피해 규모 | 중간 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [공식] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 벨기에 보험사 AG가 IT 환경의 보조 클라우드 시스템 몇 곳이 공격받아 고객 데이터 사본이 유출됐을 수 있다고 밝혔습니다 [공식].
- 주로 이름·주소·이메일이고, 일부 고객은 계좌번호나 국가등록번호도 포함될 수 있습니다 [공식]. 서비스는 정상입니다.

## 2. 공격 기법

- 회사는 사고를 빠르게 확인해 차단했다고만 밝혔습니다. [공식] ([AG Insurance, Cyberincident bij AG: incident onder controle, dienstverlening verloopt normaal (2026.12)](https://newsroom.ag.be/cyberincident-bij-ag-incident-onder-controle-dienstverlening-verloopt-normaal))
- 침투 방법·취약점 종류는 미공개입니다. 찾아본 곳: AG 뉴스룸, 보안 매체 검색. [공식] ([AG Insurance, Cyberincident bij AG: incident onder controle, dienstverlening verloopt normaal (2026.12)](https://newsroom.ag.be/cyberincident-bij-ag-incident-onder-controle-dienstverlening-verloopt-normaal))

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 보조 클라우드 시스템에 복제된 고객 데이터 목록과 접근 계정부터 점검합니다.
- **데이터 사본:** 지원용 클라우드에는 국가등록번호 같은 식별번호를 복제하지 않습니다.

## 참고 자료

- AG Insurance, Cyberincident bij AG: incident onder controle, dienstverlening verloopt normaal (2026.12.8): https://newsroom.ag.be/cyberincident-bij-ag-incident-onder-controle-dienstverlening-verloopt-normaal

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
