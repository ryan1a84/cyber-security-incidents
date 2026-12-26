# [사고 기록] Hazel Health (학교 원격의료, 미국)

> 한 줄 요약: 시카고 11만 5천 명·버지니아 4만 2,500명 등 학생 정보. 위탁사 시스템 무단 접근, 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1211-HAZEL-HEALTH |
| 대상 | Hazel Health (학교 원격의료, 미국) |
| 구분 | 해외 |
| 발생일 | 9.4~9.9 |
| 공개일 | 12.11 |
| 유형 | 정보 유출 |
| 피해 | 시카고 11만 5천 명·버지니아 4만 2,500명 등 학생 정보 |
| 원인 | 위탁사 시스템 무단 접근, 경로 미공개 |
| 피해 규모 | 큼 |
| 공격 비용 | 중간 |
| 최초 침투 경로 (공격자 관점) | 협력사·클라우드 경유 |
| 무너진 통제 (실무 관점) | 협력사·클라우드 접근 |
| ATT&CK 초기 침투 | T1199 Trusted Relationship (추정 매핑) |
| 근거 | [보도] |
| 기록 기준일 | 2026-12-27 |

## 1. 사건 개요

- 200곳이 넘는 학군에 원격 진료·상담을 제공하는 Hazel Health가 9월 4일부터 9일까지 침해됐습니다. 버지니아주 헨라이코 학군이 12월 11일 학부모에게 알리면서 드러났습니다. [보도]
- 헨라이코 전·현 학생 약 4만 2,500명의 이름, 생년월일, 학번이 노출됐습니다. 시카고 공립학교는 12월 22일 11만 5천 명이 영향을 받았다고 발표했고 콜로라도 학군에서도 신고가 나왔습니다. [보도]
- 시카고에서는 추가 상담을 받은 약 1%의 학생에 대해 건강정보가 포함됐을 수 있습니다. 시카고는 6월에 이미 계약을 끝낸 상태였습니다. [보도]

## 2. 공격 기법

- 침투 방법·취약점 종류는 미공개입니다. [보도] ([Chalkbeat Chicago, Chicago Public Schools' former virtual therapy provider reports student data breach (2026.12)](https://www.chalkbeat.org/chicago/2026/12/23/hazel-health-data-breach-reveals-student-information/))
- 찾아본 곳: Chalkbeat Chicago, WWBT(12 On Your Side).

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 학군은 위탁사에 침입 경로와 접근된 항목을 서면으로 요구합니다.
- **계약 종료 뒤 삭제:** 위탁 계약이 끝나면 30일 안에 학생 정보를 지우고 증명서를 받습니다.

## 참고 자료

- Chalkbeat Chicago, Chicago Public Schools' former virtual therapy provider reports student data breach (2026.12.23): https://www.chalkbeat.org/chicago/2026/12/23/hazel-health-data-breach-reveals-student-information/
- WWBT(12 On Your Side), Data breach compromises information of about 42,500 current, former Henrico students (2026.12.14): https://www.12onyourside.com/2026/12/14/more-than-4200-current-former-henrico-students-impacted-by-data-breach/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
