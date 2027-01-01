# [사고 기록] 샌디에이고 지방법원 (캘리포니아주, 미국)

> 한 줄 요약: 법원 온라인 서비스 일부 중단, 재판은 정상. Microsoft 웹 서버 취약점 NemesIIS 악용.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1214-SAN-DIEGO-SUPERIOR-COURT |
| 대상 | 샌디에이고 지방법원 (캘리포니아주, 미국) |
| 구분 | 해외 |
| 발생일 | 미공개 |
| 공개일 | 12.14 |
| 유형 | 서비스 중단 |
| 피해 | 법원 온라인 서비스 일부 중단, 재판은 정상 |
| 원인 | Microsoft 웹 서버 취약점 NemesIIS 악용 |
| 피해 규모 | 중간 |
| 공격 비용 | 낮음 |
| 최초 침투 경로 (공격자 관점) | 웹·API 직접 공략 |
| 무너진 통제 (실무 관점) | 패치 |
| ATT&CK 초기 침투 | T1190 Exploit Public-Facing Application (추정 매핑) |
| 근거 | [보도] |
| 기록 기준일 | 2026-12-27 |

## 1. 사건 개요

- 캘리포니아주 샌디에이고 지방법원은 12월 14일 공지에서 사이버 사고로 온라인 서비스 일부가 중단됐다고 밝혔습니다. [보도]
- 전산팀이 활동을 차단하고 서버 여러 대를 복구했습니다. 재판 일정은 영향을 받지 않았고 민감정보 침해는 확인되지 않았습니다. [보도]

## 2. 공격 기법

- 법원은 Microsoft 웹 서버의 NemesIIS 취약점이 원인이라고 밝혔습니다. [보도] ([DysruptionHub, Cyber incident disrupts San Diego Superior Court's online services (2026.12)](https://dysruptionhub.com/san-diego-superior-court-california-online-services-cyber-incident/))
- 찾아본 곳: DysruptionHub.

## 3. 재발 방지 점검 포인트

- **NemesIIS 패치:** 외부에 열린 IIS 서버를 모두 찾아 패치하고, 패치 전 기간의 웹셸과 이상 프로세스를 점검합니다.
- **대민 서비스 분리:** 사건 조회·납부 같은 웹 서비스는 재판 일정과 사건 관리 시스템과 다른 망에 둡니다.

## 참고 자료

- DysruptionHub, Cyber incident disrupts San Diego Superior Court's online services (2026.12.15): https://dysruptionhub.com/san-diego-superior-court-california-online-services-cyber-incident/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
