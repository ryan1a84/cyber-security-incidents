# [사고 기록] 트렐릭스 (보안 업체, 미국)

> 한 줄 요약: 보안 업체 소스코드 저장소 일부 무단 접근. 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0501-TRELLIX |
| 대상 | 트렐릭스 (보안 업체, 미국) |
| 구분 | 해외 |
| 발생일 | 미공개 (4.18 이후 추가 활동 없음) |
| 공개일 | 5.1 |
| 유형 | 정보 유출 |
| 피해 | 소스코드 저장소 일부 무단 접근 |
| 원인 | 접근 경로 미공개 |
| 피해 규모 | 중간 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 보안 업체 트렐릭스가 5월 1일 소스코드 저장소 일부에 무단 접근이 있었다고 공개했습니다 [공식]. 랜섬하우스(RansomHouse)가 범행을 주장했습니다 [주장].

## 2. 공격 기법

- 소스코드 저장소 일부에서 무단 접근을 찾아 사고 대응에 들어가고 수사기관에 알렸습니다. [공식] ([Trellix, Important Update From Trellix (2026.07.15 갱신)](https://www.trellix.com/statement/))
- 배포·릴리스 과정이 바뀌거나 소스코드가 악용된 흔적은 없다고 했습니다. [공식] ([Trellix, Important Update From Trellix (2026.07.15 갱신)](https://www.trellix.com/statement/))
- 4월 18일 이후로는 성공한 무단 활동이 없었다고 밝혔습니다. [공식] ([Trellix, Important Update From Trellix (2026.07.15 갱신)](https://www.trellix.com/statement/))
- 랜섬하우스가 범행을 주장했지만 트렐릭스는 배후를 밝히지 않았습니다. [주장] ([CERT-EU, Cyber Brief 26-06 - May 2026 (2026.06)](https://cert.europa.eu/publications/threat-intelligence/cb26-06/))
- 침투 방법·취약점 종류는 미공개.
- 찾아본 곳: 트렐릭스 공식 성명, CERT-EU 5월 브리프, Privacy Guides 주간 정리(BleepingComputer 인용).

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 소스코드 저장소 접근 계정·토큰과 외부 협업자 권한부터 점검합니다.
- **빌드 무결성:** 저장소 침해를 가정해 릴리스 서명과 빌드 산출물 검증을 분리해 둡니다.

## 참고 자료

- Trellix, Important Update From Trellix (2026.07.15 갱신): https://www.trellix.com/statement/
- CERT-EU, Cyber Brief 26-06 - May 2026 (2026.06): https://cert.europa.eu/publications/threat-intelligence/cb26-06/
- Privacy Guides, Data Breach Roundup (May 1 - May 7, 2026) (2026.05.11): https://www.privacyguides.org/news/2026/05/11/data-breach-roundup-may-1-may-7-2026/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
