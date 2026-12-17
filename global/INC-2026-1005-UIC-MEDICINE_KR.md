# [사고 기록] 일리노이대 시카고 의과대학 (미국)

> 한 줄 요약: 의과대학 일부 시스템이 랜섬웨어로 멈추고 데이터 일부 탈취. 진료 영향 없음, 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1005-UIC-MEDICINE |
| 대상 | 일리노이대 시카고 의과대학 (미국) |
| 구분 | 해외 |
| 발생일 |  |
| 공개일 | 10.5 |
| 유형 | 랜섬웨어 |
| 피해 | 의대 일부 시스템 중단, 서버 데이터 일부 탈취 |
| 원인 | 랜섬웨어(Booba 주장), 침투 경로 미공개 |
| 피해 규모 | 작음 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 일리노이대 시카고(UIC)가 의과대학 일부 시스템을 막은 랜섬웨어 공격을 확인했고, 서버에서 정보 일부가 탈취됐다고 밝혔습니다 [공식].
- 주 네트워크와 UI Health 진료에는 영향이 없었고, 시스템은 모두 복구됐습니다 [공식].
- 신생 그룹 Booba가 344GB를 가져갔다고 주장했습니다 [주장].

## 2. 공격 기법

- 침투 방법·취약점 종류는 미공개입니다.
- 침투 방법은 공개되지 않았습니다. SentinelOne은 Booba를 Frag 랜섬웨어의 이름만 바꾼 조직으로 봅니다. [보도] ([The Record, University of Illinois Chicago affected by ransomware attack on medical school (2026.10.5)](https://therecord.media/ransomware-university-illinois-chicago))
- 찾아본 곳: 대학 발표를 인용한 The Record 보도.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 단과대학 단위로 운영되는 서버·원격접속 경로를 중앙에서 목록화하고 패치·MFA를 맞춥니다.
- **피해 줄이기:** 의대 연구·학사 시스템을 진료망과 분리한 현재 구조를 유지하고, 격리 백업으로 복구 시간을 줄입니다.

## 참고 자료

- The Record, University of Illinois Chicago affected by ransomware attack on medical school (2026.10.5): https://therecord.media/ransomware-university-illinois-chicago

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
