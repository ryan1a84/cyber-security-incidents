# [사고 기록] Frontwave 경유 VodafoneZiggo (쿠폰 대행, 네덜란드)

> 한 줄 요약: 고객·직원 약 14만 8천 명 이름·이메일·고객번호. 쿠폰 대행사 Frontwave 침해, 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1216-FRONTWAVE-VODAFONEZIGGO |
| 대상 | Frontwave 경유 VodafoneZiggo (쿠폰 대행, 네덜란드) |
| 구분 | 해외 |
| 발생일 | 미공개 |
| 공개일 | 12.16 |
| 유형 | 정보 유출 |
| 피해 | 고객·직원 약 14만 8천 명 이름·이메일·고객번호 |
| 원인 | 쿠폰 대행사 Frontwave 침해, 경로 미공개 |
| 피해 규모 | 큼 |
| 공격 비용 | 중간(추정) |
| 최초 침투 경로 (공격자 관점) | 협력사·클라우드 경유 |
| 무너진 통제 (실무 관점) | 협력사·클라우드 접근 |
| ATT&CK 초기 침투 | T1199 Trusted Relationship (추정 매핑) |
| 근거 | [보도] |
| 기록 기준일 | 2026-12-27 |

## 1. 사건 개요

- 통신사 VodafoneZiggo의 쿠폰 대행사 Frontwave가 공격받아 고객·직원 약 14만 8천 명의 정보가 유출됐습니다. 12.16 공개됐습니다. [보도]
- 이름·이메일·고객번호·쿠폰 정보와 일부 휴대전화번호이며, 비밀번호·계좌·주소는 제외됐습니다. 쿠폰 사용은 중단했습니다. [보도]

## 2. 공격 기법

- 통신사 시스템이 아니라 쿠폰 발급을 맡은 협력사가 뚫렸습니다. [보도] ([BusinessWise, Alle grote cyberaanvallen en hacks in Nederland in 2026 (2026.12)](https://www.businesswise.nl/strategie/overzicht-hacks-cyberaanvallen-nederland-2026~72d1dc0))
- 침투 방법·취약점 종류는 미공개입니다. [보도] ([BusinessWise, Alle grote cyberaanvallen en hacks in Nederland in 2026 (2026.12)](https://www.businesswise.nl/strategie/overzicht-hacks-cyberaanvallen-nederland-2026~72d1dc0))
- 찾아본 곳: BusinessWise.

## 3. 재발 방지 점검 포인트

- **위탁사 데이터 최소화:** 외부 업체에 넘기는 고객 항목을 업무에 꼭 필요한 것으로 줄이고, 끝난 데이터는 삭제 확인서를 받습니다.
- **위탁사 접근 통제:** 외부 업체 시스템의 조회 권한을 업무 단위로 나누고, 대량 내려받기가 생기면 우리 쪽에도 알림이 오게 계약에 넣습니다.
- **사칭 피싱 안내:** 이름·연락처가 나간 고객에게 어떤 항목이 유출됐는지와 의심 연락 신고 창구를 함께 알립니다.

## 참고 자료

- BusinessWise, Alle grote cyberaanvallen en hacks in Nederland in 2026 (2026.12.25): https://www.businesswise.nl/strategie/overzicht-hacks-cyberaanvallen-nederland-2026~72d1dc0

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
