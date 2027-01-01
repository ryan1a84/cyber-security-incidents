# [사고 기록] Booking.com (네덜란드)

> 한 줄 요약: 예약 정보 무단 열람, 예약 PIN 일괄 재설정. 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0412-BOOKING-COM |
| 대상 | Booking.com (네덜란드) |
| 구분 | 해외 |
| 발생일 | - |
| 공개일 | 4.12 |
| 유형 | 정보 유출 |
| 피해 | 예약 정보(이름·연락처·숙소 대화) 무단 열람 |
| 원인 | 시스템 무단 접근, 경로 미공개 |
| 피해 규모 | 작음 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- Booking.com이 일부 투숙객 예약 정보에 제3자가 접근했다고 4월 11~12일 주말 고객 메일로 알리고 예약 PIN을 일괄 재설정했습니다 [공식]. 피해 규모는 밝히지 않았습니다.

## 2. 공격 기법

- '의심 활동'을 발견했고 제3자가 일부 투숙객의 예약 정보에 접근했다고 고객에게 메일로 알렸습니다. [공식] ([BleepingComputer, New Booking.com data breach forces reservation PIN resets (2026.4.13)](https://www.bleepingcomputer.com/news/security/new-bookingcom-data-breach-forces-reservation-pin-resets/))
- 이름·이메일·주소·전화번호와 숙소와 주고받은 메시지가 포함됐습니다. [공식] ([BleepingComputer, New Booking.com data breach forces reservation PIN resets (2026.4.13)](https://www.bleepingcomputer.com/news/security/new-bookingcom-data-breach-forces-reservation-pin-resets/))
- 기존·과거 예약의 PIN을 강제로 바꿨고, 피해 인원은 밝히지 않았습니다. [공식] ([BleepingComputer, New Booking.com data breach forces reservation PIN resets (2026.4.13)](https://www.bleepingcomputer.com/news/security/new-bookingcom-data-breach-forces-reservation-pin-resets/))
- 같은 주말 예약 정보를 언급하는 사기 연락 제보가 있었으나 관련성은 확인되지 않았습니다. [보도] ([BleepingComputer, New Booking.com data breach forces reservation PIN resets (2026.4.13)](https://www.bleepingcomputer.com/news/security/new-bookingcom-data-breach-forces-reservation-pin-resets/))
- 침투 방법·취약점 종류는 미공개
- 찾아본 곳: BleepingComputer, Check Point 주간 보고서

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 숙소 파트너용 관리 계정(엑스트라넷) 접근 경로와 계정 보호부터 점검합니다.
- **2차 피싱:** 예약 정보가 새면 예약 확인 수단을 바로 바꾸고 고객에게 사칭 연락을 경고합니다.

## 참고 자료

- BleepingComputer, New Booking.com data breach forces reservation PIN resets (2026.4.13): https://www.bleepingcomputer.com/news/security/new-bookingcom-data-breach-forces-reservation-pin-resets/
- Check Point Research, 20th April – Threat Intelligence Report (2026.4.20): https://research.checkpoint.com/2026/20th-april-threat-intelligence-report/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
