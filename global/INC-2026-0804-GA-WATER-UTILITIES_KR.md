# [사고 기록] 조지아주 수도사업자 Columbus Water Works·Clayton County Water Authority (미국)

> 한 줄 요약: 26만 명 급수 Columbus Water Works가 침해 확인. 인근 Clayton County는 단수 원인을 공격 가능성으로 조사.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0804-GA-WATER-UTILITIES |
| 대상 | 조지아주 수도사업자 Columbus Water Works·Clayton County Water Authority (미국) |
| 구분 | 해외 |
| 발생일 | 2026.7 말 |
| 공개일 | 8.4 |
| 유형 | OT 공격 |
| 피해 | Columbus 침해 확인(급수 영향 없음), Clayton 일부 단수 조사 |
| 원인 | 경로 미공개, 외부 노출 PLC 노린 이란 연계 공격 추정 |
| 피해 규모 | 중간 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-29 |

## 1. 사건 개요

- Columbus Water Works(26만여 명 급수)는 8월 4일 전주에 침해를 당했다고 밝혔고, 급수에는 영향이 없었다고 했습니다 [공식].
- Clayton County Water Authority(25만여 명 급수)는 8월 3일 전주 서비스 장애로 일부 지역 단수가 있었고 사이버 공격 가능성을 조사 중이라고 했습니다 [공식].
- 두 곳 모두 수돗물은 안전하다고 했습니다 [공식].
- 같은 날(7.27) 코웨타 카운티 수도국도 제어 시스템에 침입당했습니다. 공격자가 휴대통신망 경로로 들어와 비밀번호를 바꿨고 직원들이 수동으로 운전했습니다. 급수 3만 1천여 곳의 공급과 고객 정보에는 영향이 없었습니다. [보도]

## 2. 공격 기법

- CISA는 7월 30일 수도·하수 부문 PLC를 노리는 공격이 크게 늘었다고 경보를 냈고, 공격자가 비밀번호를 바꿔 운영자를 잠그고 IP를 바꿔 PLC 연결을 끊었다고 했습니다. [공식] ([AJC, 조지아 수도시설 해킹, 소형 컴퓨터가 통로였나 (2026.8)](https://www.ajc.com/business/2026/08/georgia-water-systems-were-hacked-were-mini-computers-the-way-in/))
- 조지아 수도 전문가 협회 회람은 공격자를 이란 연계로 봤습니다. [보도] ([AJC, 조지아 수도시설 해킹, 소형 컴퓨터가 통로였나 (2026.8)](https://www.ajc.com/business/2026/08/georgia-water-systems-were-hacked-were-mini-computers-the-way-in/))
- 두 사업자는 침투 경로를 확인하지 않았고, Clayton은 PLC 관련 여부도 확인하지 못했다고 했습니다. [보도] ([AJC, 조지아 수도시설 해킹, 소형 컴퓨터가 통로였나 (2026.8)](https://www.ajc.com/business/2026/08/georgia-water-systems-were-hacked-were-mini-computers-the-way-in/))
- 침투 방법·취약점 종류는 미공개.
- 찾아본 곳: AJC(사업자 입장·CISA 경보 인용), cm-alliance 8월 정리.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 수도시설 PLC·HMI가 인터넷에 직접 노출됐는지부터 확인하고, 기본 비밀번호를 바꿉니다.
- **피해 줄이기:** PLC 비밀번호·IP가 바뀌어도 현장에서 수동 운전으로 돌릴 수 있게 절차와 백업 설정을 준비합니다.

## 참고 자료

- The Atlanta Journal-Constitution, Georgia water systems were hacked. Were minicomputers the way in? (2026.8.5): https://www.ajc.com/business/2026/08/georgia-water-systems-were-hacked-were-mini-computers-the-way-in/
- DysruptionHub, 코웨타 카운티 수도 제어 시스템 침입 (2026.8.7): https://dysruptionhub.com/coweta-county-water-cyberattack-georgia/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
