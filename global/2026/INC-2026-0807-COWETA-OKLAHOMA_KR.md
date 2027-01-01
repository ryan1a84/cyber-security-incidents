# [사고 기록] 코위타시 (오클라호마주, 미국)

> 한 줄 요약: 시청 PC·문서·재무 시스템 암호화, 민원·카드 납부 중단. 랜섬웨어 감염(Anubis), 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0807-COWETA-OKLAHOMA |
| 대상 | 코위타시 (오클라호마주, 미국) |
| 구분 | 해외 |
| 발생일 | 8.5 |
| 공개일 | 8.7 |
| 유형 | 랜섬웨어 |
| 피해 | 시청 PC·문서·재무 시스템 암호화, 민원·카드 납부 중단 |
| 원인 | 랜섬웨어 감염(Anubis), 경로 미공개 |
| 피해 규모 | 중간 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [보도] |
| 기록 기준일 | 2026-12-28 |

## 1. 사건 개요

- 8.5: 시청 전산이 멈췄습니다. 8.7 시가 랜섬웨어라고 밝혔습니다. [보도]
- 시는 몸값을 내지 않고 외부 백업으로 복구하기로 했습니다. 911·경찰·소방은 다른 망이라 정상입니다. [보도]
- 카드 결제 정보는 시 서버에 없어 유출되지 않았다고 했습니다. [보도]

## 2. 공격 기법

- Anubis 랜섬웨어가 문서와 재무 시스템을 암호화했습니다. 침투 방법은 미공개입니다. [보도] ([KRMG, City of Coweta refuses to pay ransom (2026.8.10)](https://krmg.com/2026/08/10/city-of-coweta-refuses-to-pay-ransom-after-system-wide-cyberattack/))
- 찾아본 곳: DysruptionHub, KRMG.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 외부 백업에서 실제로 복구되는지 분기마다 시험합니다.

## 참고 자료

- DysruptionHub, Coweta, Oklahoma, ransomware shuts down city computers (2026.8.7): https://dysruptionhub.com/coweta-oklahoma-ransomware-city-systems/
- KRMG, City of Coweta refuses to pay ransom (2026.8.10): https://krmg.com/2026/08/10/city-of-coweta-refuses-to-pay-ransom-after-system-wide-cyberattack/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
