# [사고 기록] 헝가리 국고청 Magyar Államkincstár (농업·농촌개발 지급기관, 헝가리)

> 한 줄 요약: 농업 보조금 지급기관 망에서 직원 PC 파일 암호화. 고객 데이터 유출 증거는 없다고 발표.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0802-HU-STATE-TREASURY |
| 대상 | 헝가리 국고청 Magyar Államkincstár (농업·농촌개발 지급기관, 헝가리) |
| 구분 | 해외 |
| 발생일 |  |
| 공개일 | 8.2 |
| 유형 | 랜섬웨어 |
| 피해 | 직원 PC 파일 암호화, 농업 지급 전자서비스 제한 |
| 원인 | IT 인프라 일부 공격, 러시아 서버 발원 추정 |
| 피해 규모 | 중간 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 헝가리 국고청은 IT 인프라 일부가 사이버 공격을 받았다고 8월 2일 현지 매체에 확인했습니다 [공식].
- 피해는 농업·농촌개발 자금을 집행하는 국가지급기관 망에 몰렸고, 일부 전자 서비스가 제한 운영됐습니다 [공식].
- 국가사이버보안센터가 대응을 지원했고 개인정보 감독기관 NAIH에 신고했습니다 [공식].

## 2. 공격 기법

- 일부 직원 PC의 파일이 암호화돼 해당 서버를 망에서 떼어 냈습니다. [공식] ([Daily News Hungary, 헝가리 국고청 사이버공격 (2026.8)](https://dailynewshungary.com/cyberattack-state-treasury-russia-servers/))
- 초기 분석에선 공격이 러시아 서버에서 들어온 것으로 봤지만 공격 주체는 밝히지 않았습니다. [공식] ([Daily News Hungary, 헝가리 국고청 사이버공격 (2026.8)](https://dailynewshungary.com/cyberattack-state-treasury-russia-servers/))
- Comparitech는 이 건을 8월 확인된 정부기관 랜섬웨어 공격으로 집계했습니다. [보도] ([Comparitech, 2026년 8월 랜섬웨어 정리 (2026.8)](https://www.comparitech.com/news/ransomware-roundup-august-2026/))
- 침투 방법·취약점 종류는 미공개.
- 찾아본 곳: Daily News Hungary(국고청 입장 인용), Comparitech 8월 랜섬웨어 정리, cm-alliance 8월 정리.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 보조금 지급처럼 외부와 연결된 업무망은 외부 접속 장비와 관리자 계정부터 점검합니다.
- **피해 줄이기:** 지급 업무 서버와 직원 PC 망을 나눠 암호화가 번지지 않게 합니다.

## 참고 자료

- Daily News Hungary, 헝가리 국고청 사이버공격, 러시아 서버 경유 추정 (2026.8.3): https://dailynewshungary.com/cyberattack-state-treasury-russia-servers/
- Comparitech, Ransomware roundup: August 2026 (2026.8 집계): https://www.comparitech.com/news/ransomware-roundup-august-2026/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
