# [사고 기록] 미국 수도시설 PLC 연쇄 공격 (12개 주 100여 곳, 미국)

> 한 줄 요약: 제어기 약 2천 대 잠김, 일부 급수 중단 약 2시간, 수질 영향 없음. 인터넷·휴대통신망에 노출된 로크웰 PLC 접근, 비밀번호·IP 변경.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0730-US-WATER-PLC-CAMPAIGN |
| 대상 | 미국 수도시설 PLC 연쇄 공격 (12개 주 100여 곳, 미국) |
| 구분 | 해외 |
| 발생일 | 7.26 |
| 공개일 | 7.30 |
| 유형 | OT 공격 |
| 피해 | 제어기 약 2천 대 잠김, 일부 급수 중단 약 2시간, 수질 영향 없음 |
| 원인 | 인터넷·휴대통신망에 노출된 로크웰 PLC 접근, 비밀번호·IP 변경 |
| 피해 규모 | 큼 |
| 공격 비용 | 낮음(추정) |
| 최초 침투 경로 (공격자 관점) | 웹·API 직접 공략 (추정) |
| 무너진 통제 (실무 관점) | 자산·데이터 (추정) |
| ATT&CK 초기 침투 | T1190 Exploit Public-Facing Application (추정 매핑) |
| 근거 | [보도] |
| 기록 기준일 | 2026-12-30 |

## 1. 사건 개요

- 7.26~7.27: 수도시설 100여 곳의 MicroLogix 제어기 약 2천 대가 잠겼습니다. 7.28~7.31에는 악성코드 TURNTAG가 CompactLogix 약 300대를 노렸습니다. [보도]
- 7.30: FBI가 7개 주 이상의 피해를 확인했습니다. EPA는 12개 주 100여 곳으로 봅니다. [보도]
- 앨라배마: 칠더스버그 수도국이 수동 운전으로 바꿨습니다. [보도]
- 뉴저지: 케이프메이와 우드바인은 7.27 원격 감시·통신이 끊겼습니다. 해밀턴 타운십은 8.5 시도를 막았습니다. [보도]
- 미시간: 앨피나 타운십은 감시가 끊겨 PLC를 다시 설정했고, 브라운시티는 약 2시간 생산이 멈췄습니다. 앨고낵도 피해를 봤습니다. [보도]
- 사우스다코타: 래피드시티는 하수 펌프장 침입 시도를 막았습니다. [보도]
- 미네소타(INC-2026-0727-MINNESOTA-WATER-OT)와 조지아(INC-2026-0804-GA-WATER-UTILITIES)는 따로 기록했습니다.

## 2. 공격 기법

- 공격자는 비밀번호와 IP를 바꿔 운영자를 잠갔습니다. 브라운시티·앨고낵은 휴대통신 모뎀이 통로였습니다. [보도] ([DysruptionHub, 2026년 7월 말 PLC 공격 정리 (2026.12.17)](https://dysruptionhub.com/incidents/campaigns/late-july-2026-plc-attacks/))
- 이란 연계라는 분석이 있지만 드라고스는 배후를 특정하지 않았습니다. [보도] ([DysruptionHub, 2026년 7월 말 PLC 공격 정리 (2026.12.17)](https://dysruptionhub.com/incidents/campaigns/late-july-2026-plc-attacks/))
- 찾아본 곳: DysruptionHub 캠페인 정리, SecurityWeek. 각 시설 발표 원문은 읽지 않음.

## 3. 재발 방지 점검 포인트

- **PLC 노출:** PLC와 휴대통신 모뎀을 인터넷에서 떼고 VPN 뒤에 둡니다.
- **복구:** PLC 프로그램과 설정을 오프라인으로 백업하고 수동 운전을 연습합니다.

## 참고 자료

- DysruptionHub, 2026년 7월 말 PLC 공격 정리 (2026.12.17): https://dysruptionhub.com/incidents/campaigns/late-july-2026-plc-attacks/
- SecurityWeek, 뉴저지·앨라배마 수도시설도 표적 (2026.8.10): https://www.securityweek.com/new-jersey-alabama-join-states-targeted-in-water-cyberattacks/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
