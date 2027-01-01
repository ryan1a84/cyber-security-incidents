# [사고 기록] Loblaw (캐나다 최대 식품·약국 유통사, 캐나다)

> 한 줄 요약: 캐나다 최대 유통사 고객 기본 정보 유출, 전 고객 세션 강제 종료. 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0312-LOBLAW |
| 대상 | Loblaw (캐나다 최대 식품·약국 유통사, 캐나다) |
| 구분 | 해외 |
| 발생일 | - |
| 공개일 | 3.12 |
| 유형 | 정보 유출 |
| 피해 | 고객 이름·전화·이메일 유출, 전 고객 강제 로그아웃 |
| 원인 | 비핵심 IT 네트워크 일부 침해, 경로 미공개 |
| 피해 규모 | 작음 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- Loblaw가 3월 둘째 주 고객에게 데이터 유출을 알렸습니다 [공식]. 영향 고객 수는 밝히지 않았습니다.
- 모든 고객을 로그아웃시키고 비밀번호 변경을 권고했습니다 [공식].

## 2. 공격 기법

- 회사는 의심스러운 활동을 탐지해 IT 네트워크 중 "격리된 비핵심 영역"에서 침입을 찾았다고 밝혔습니다. [공식] ([BleepingComputer, Canadian retail giant Loblaw notifies customers of data breach (2026.3)](https://www.bleepingcomputer.com/news/security/canadian-retail-giant-loblaw-notifies-customers-of-data-breach/))
- 유출 항목은 이름·전화번호·이메일이며 카드·건강·비밀번호 정보 유출 증거는 없다고 했습니다. [공식] ([BleepingComputer, Canadian retail giant Loblaw notifies customers of data breach (2026.3)](https://www.bleepingcomputer.com/news/security/canadian-retail-giant-loblaw-notifies-customers-of-data-breach/))
- 보도 시점에 범행을 주장한 조직은 없었습니다. [보도] ([BleepingComputer, Canadian retail giant Loblaw notifies customers of data breach (2026.3)](https://www.bleepingcomputer.com/news/security/canadian-retail-giant-loblaw-notifies-customers-of-data-breach/))
- 침투 방법·취약점 종류는 미공개.
- 찾아본 곳: BleepingComputer 보도, Check Point 3월 16일 주간 위협 보고서.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** "비핵심" 영역에 고객 정보가 있었던 만큼 고객 정보가 흘러간 시스템 목록부터 다시 정리합니다.
- **세션 일괄 종료:** 침해 확인 즉시 전 고객 세션을 끊을 수 있는 절차를 유지합니다.

## 참고 자료

- BleepingComputer, Canadian retail giant Loblaw notifies customers of data breach (2026.3.12): https://www.bleepingcomputer.com/news/security/canadian-retail-giant-loblaw-notifies-customers-of-data-breach/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
