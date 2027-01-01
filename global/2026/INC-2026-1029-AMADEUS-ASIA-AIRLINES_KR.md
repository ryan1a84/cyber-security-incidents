# [사고 기록] Amadeus 경유 항공사 (일본·홍콩·싱가포르·말레이시아)

> 한 줄 요약: JAL 약 9.2만 명, 캐세이 약 5.3만·싱가포르항공 약 4.6만 건, 일부 여권. 예약 표시 환경 취약점, Amadeus 시스템 계정 로그인 정보 악용.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1029-AMADEUS-ASIA-AIRLINES |
| 대상 | Amadeus 경유 항공사 (일본·홍콩·싱가포르·말레이시아) |
| 구분 | 해외 |
| 발생일 | 2023.8.10~2026.9.23 (JAL 기준 접근 기간) |
| 공개일 | 10.29 |
| 유형 | 공급망 |
| 피해 | JAL 약 9.2만 명, 캐세이 약 5.3만·싱가포르항공 약 4.6만 건, 일부 여권 |
| 원인 | 예약 표시 환경 취약점, Amadeus 시스템 계정 로그인 정보 악용 |
| 피해 규모 | 큼 |
| 공격 비용 | 중간 |
| 최초 침투 경로 (공격자 관점) | 협력사·클라우드 경유 |
| 무너진 통제 (실무 관점) | 협력사·클라우드 접근 |
| ATT&CK 초기 침투 | T1199 (추정) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 10월 29일 JAL이 IT 위탁사 Amadeus 경유 고객 정보 유출을 알렸습니다. 약 9.2만 명 가운데 약 2천 명은 여권번호·국적·연락처·마일리지 번호까지 나갔습니다 [보도].
- 이어 ANA·캐세이퍼시픽(약 5.3만 건)·싱가포르항공(약 4.6만 건)·말레이시아항공도 피해를 공개했습니다. 한국 항공사 피해는 국내 기록(INC-2026-1023-AMADEUS-KAL-ASIANA)에 따로 둡니다 [보도].
- JAL 기준 무단 접근 기간은 2023.8.10~2026.9.23이고, Amadeus는 10월 23일 JAL에 통보했습니다. 카드·결제 정보는 없었습니다 [보도].

## 2. 공격 기법

- Amadeus는 10월 1일 예약 표시(booking display) 환경 취약점을 찾았다고 밝혔습니다. [보도] ([BleepingComputer, Japan Airlines suffers third-party data breach exposing passenger info (2026.10.29)](https://bleepingcomputer.com/news/security/japan-airlines-suffers-third-party-data-breach-exposing-passenger-info))
- 캐세이는 공격자가 Amadeus 시스템 계정에 배정된 로그인 정보를 썼다고 전했습니다. [보도] ([The Record, Asian airlines announce data breach after IT provider incident (2026.11.4)](https://therecord.media/asian-airlines-announce-data-breach-it-provider-incident))
- Amadeus는 취약점을 고치고 모니터링을 강화했다고 했지만 전체 피해 항공사·인원은 밝히지 않았습니다. [공식] ([The Record, Asian airlines announce data breach after IT provider incident (2026.11.4)](https://therecord.media/asian-airlines-announce-data-breach-it-provider-incident))
- Amadeus는 이 취약점이 랜섬웨어에 쓰인 정황은 없다고 했습니다. [공식] ([The Record, Asian airlines announce data breach after IT provider incident (2026.11.4)](https://therecord.media/asian-airlines-announce-data-breach-it-provider-incident))

## 3. 재발 방지 점검 포인트

- **위탁 예약 계정:** PSS 위탁사에 자사 데이터를 조회하는 시스템 계정 목록과 MFA 적용 여부를 받아 확인합니다. (추정 경로 기준)
- **위탁사 로그:** 위탁사에서 자사 PNR 대량 조회 기록을 받아 이상을 봅니다.
- **PNR 교체:** 노출된 예약번호는 바꾸고 해당 고객에게 피싱 주의를 알립니다.

## 참고 자료

- BleepingComputer, Japan Airlines suffers third-party data breach exposing passenger info (2026.10.29): https://bleepingcomputer.com/news/security/japan-airlines-suffers-third-party-data-breach-exposing-passenger-info
- The Record, Asian airlines announce data breach after IT provider incident (2026.11.4): https://therecord.media/asian-airlines-announce-data-breach-it-provider-incident

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
