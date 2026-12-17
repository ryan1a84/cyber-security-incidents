# [사고 기록] 위노나 카운티 (미네소타주, 미국)

> 한 줄 요약: 랜섬웨어로 행정 서비스 중단, 주 방위군 사이버 인력 투입. 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0410-WINONA-COUNTY |
| 대상 | 위노나 카운티 (미네소타주, 미국) |
| 구분 | 해외 |
| 발생일 | 4.7 |
| 공개일 | 4.10 |
| 유형 | 랜섬웨어 |
| 피해 | 카운티 전산·디지털 행정 서비스 중단 |
| 원인 | 랜섬웨어 감염, 침투 경로 미공개 |
| 피해 규모 | 큼 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 위노나 카운티가 랜섬웨어 공격을 받아 주요 시스템과 디지털 서비스가 멈췄습니다 [공식]. 주지사가 미네소타 주 방위군 사이버 전문가 15명을 보냈고, 올해 1월에 이어 두 번째 공격이었습니다 [보도].

## 2. 공격 기법

- 카운티는 화요일(4.7) 네트워크에서 랜섬웨어 공격을 탐지하고 영향받은 시스템을 내렸습니다. 긴급 서비스는 유지됐습니다. [공식] ([CBS News Minnesota, Minnesota National Guard deployed to help Winona County after cyberattack (2026.4)](https://www.cbsnews.com/minnesota/news/minnesota-national-guard-winona-county-cyberattack/))
- 초기 조사에서 1월 공격과는 다른 공격자로 보인다고 카운티가 밝혔습니다. [공식] ([CBS News Minnesota, Minnesota National Guard deployed to help Winona County after cyberattack (2026.4)](https://www.cbsnews.com/minnesota/news/minnesota-national-guard-winona-county-cyberattack/))
- Interlock 그룹이 1.9TB 탈취를 주장했지만 확인되지 않았습니다. [주장] ([Comparitech, Ransomware roundup: April 2026 (2026.4 정리)](https://comparitech.com/news/ransomware-roundup-april-2026))
- 침투 방법·취약점 종류는 미공개.
- 찾아본 곳: CBS News, Comparitech·BlackFog 4월 랜섬웨어 정리.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 1월 사고 뒤 남은 원격접속·외부 노출 장비와 관리자 계정을 다시 점검합니다.
- **복구:** 행정 시스템 오프라인 백업과 수기 업무 절차를 미리 마련합니다.

## 참고 자료

- CBS News Minnesota, Minnesota National Guard deployed to help Winona County after cyberattack (2026.4): https://www.cbsnews.com/minnesota/news/minnesota-national-guard-winona-county-cyberattack/
- Comparitech, Ransomware roundup: April 2026 (2026.4 정리): https://comparitech.com/news/ransomware-roundup-april-2026

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
