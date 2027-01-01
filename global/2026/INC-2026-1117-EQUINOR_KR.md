# [사고 기록] Equinor (노르웨이)

> 한 줄 요약: 일부 IT 시스템 장애, 생산 정상, 유출 없음. 미공개(바이러스형 아님, 표적 공격 아닌 것으로 판단).

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1117-EQUINOR |
| 대상 | Equinor (노르웨이) |
| 구분 | 해외 |
| 발생일 | 11.17 |
| 공개일 | 11.17 |
| 유형 | 서비스 중단 |
| 피해 | 일부 IT 시스템 장애, 생산 정상, 유출 없음 |
| 원인 | 미공개(바이러스형 아님, 표적 공격 아닌 것으로 판단) |
| 피해 규모 | 작음 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [공식] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 노르웨이 에너지 기업 Equinor가 11월 17일 일부 IT 시스템에 대한 진행 중인 공격을 탐지했다고 밝혔고, 20일 공격을 멈췄다고 했습니다 [공식].
- 생산은 내내 정상이었고 데이터 유출·변조 흔적은 없다고 했습니다 [공식].

## 2. 공격 기법

- 회사는 바이러스형 공격이 아니어서 확산 위험은 없다고 밝혔습니다. [공식] ([Equinor, Cyber-attack stopped (2026.11)](https://www.equinor.com/news/20261711-equinor-detected-cyber-attack))
- 공격이 Equinor만 노린 것으로 보이지 않는다고 했습니다. [공식] ([Equinor, Cyber-attack stopped (2026.11)](https://www.equinor.com/news/20261711-equinor-detected-cyber-attack))
- 침투 방법·취약점 종류는 미공개입니다. 찾아본 곳: Equinor 공지, 보안 매체 검색. [공식] ([Equinor, Cyber-attack stopped (2026.11)](https://www.equinor.com/news/20261711-equinor-detected-cyber-attack))

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 사무 IT와 생산 제어망이 분리돼 있는지 이번 기회에 다시 확인합니다.
- **장기 대응:** 며칠 이어지는 공격에 대비해 외부 노출 서비스의 단계별 차단 기준을 정합니다.

## 참고 자료

- Equinor, Cyber-attack stopped (2026.11.17~20): https://www.equinor.com/news/20261711-equinor-detected-cyber-attack

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
