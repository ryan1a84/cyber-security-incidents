# [사고 기록] 유엔난민기구 UNHCR (난민 보건정보시스템 iRHIS, 국제기구)

> 한 줄 요약: 66만 명, 이 중 14만 명 보건 정보. iRHIS 플랫폼 취약점 악용, 상세 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1204-UNHCR-IRHIS |
| 대상 | 유엔난민기구 UNHCR (난민 보건정보시스템 iRHIS, 국제기구) |
| 구분 | 해외 |
| 발생일 | 미공개 |
| 공개일 | 12.4 |
| 유형 | 정보 유출 |
| 피해 | 66만 명, 이 중 14만 명 보건 정보 |
| 원인 | iRHIS 플랫폼 취약점 악용, 상세 미공개 |
| 피해 규모 | 큼 |
| 공격 비용 | 낮음(추정) |
| 최초 침투 경로 (공격자 관점) | 웹·API 직접 공략 (추정) |
| 무너진 통제 (실무 관점) | 패치 (추정) |
| ATT&CK 초기 침투 | T1190 Exploit Public-Facing Application (추정 매핑) |
| 근거 | [공식·보도] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 유엔난민기구(UNHCR)가 난민 보건·영양 데이터를 관리하는 iRHIS가 뚫려 11개국 66만 명 정보가 나갔다고 밝혔습니다 [공식].
- 이 중 14만 명은 민감한 보건 정보까지 포함됐습니다 [공식].

## 2. 공격 기법

- 12월 4일(금) 성명에서 iRHIS가 취약점을 통해 침해됐다고 밝혔습니다. 취약점 종류와 공격 시점은 미공개입니다. [공식] ([The Record, UNHCR says 660,000 impacted by data breach (2026.12)](https://therecord.media/unhcr-says-660000-impacted-data-breach-refugees))
- 방글라데시·케냐·에티오피아·남수단 등 11개국 66만 명의 이름·이메일·직업 등이 나갔고, 14만 명은 보건·진료 정보까지 포함됐습니다. [공식] ([The Record, UNHCR says 660,000 impacted by data breach (2026.12)](https://therecord.media/unhcr-says-660000-impacted-data-breach-refugees))
- 공격 주체는 모르며 범행을 주장한 조직도 없습니다. [보도] ([The Record, UNHCR says 660,000 impacted by data breach (2026.12)](https://therecord.media/unhcr-says-660000-impacted-data-breach-refugees))

## 3. 재발 방지 점검 포인트

- **보건 플랫폼 패치:** 인도적 지원용 보건 데이터 플랫폼의 외부 노출 구간을 점검하고 패치 기한을 정합니다. (추정 경로 기준)
- **보건 정보 분리:** 난민 신원 정보와 보건 기록을 분리 저장하고 대량 조회를 탐지합니다.

## 참고 자료

- The Record, UNHCR says 660,000 impacted by data breach (2026.12.7): https://therecord.media/unhcr-says-660000-impacted-data-breach-refugees

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
