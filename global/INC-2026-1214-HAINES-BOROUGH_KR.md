# [사고 기록] 헤인즈 버러 (알래스카주, 미국)

> 한 줄 요약: 이메일 서버 격리·재구축, 주민 의견 메일 유실. Microsoft 서버 소프트웨어 IIS 치명 취약점 공격.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1214-HAINES-BOROUGH |
| 대상 | 헤인즈 버러 (알래스카주, 미국) |
| 구분 | 해외 |
| 발생일 | 12.13 |
| 공개일 | 12.14 |
| 유형 | 서비스 중단 |
| 피해 | 이메일 서버 격리·재구축, 주민 의견 메일 유실 |
| 원인 | Microsoft 서버 소프트웨어 IIS 치명 취약점 공격 |
| 피해 규모 | 작음 |
| 공격 비용 | 낮음 |
| 최초 침투 경로 (공격자 관점) | 웹·API 직접 공략 |
| 무너진 통제 (실무 관점) | 패치 |
| ATT&CK 초기 침투 | T1190 Exploit Public-Facing Application (추정 매핑) |
| 근거 | [보도] |
| 기록 기준일 | 2026-12-27 |

## 1. 사건 개요

- 알래스카주 헤인즈 버러는 12월 13일 밤 Microsoft 서버가 공격받은 흔적을 발견해 바로 격리했고, 다음 날까지 직원 이메일이 끊겼습니다. [보도]
- 외부 업체가 밤새 서버를 다시 만들었습니다. 주말에 주민이 보낸 회의 의견 메일은 되살리지 못해 임시 주소로 다시 받았습니다. 담당자는 실제 침해로 보지 않으며 유출된 민감정보도 파악된 것이 없다고 했습니다. [보도]

## 2. 공격 기법

- 담당자는 전 세계 기업이 영향을 받은 Microsoft IIS의 치명 취약점과 관련 있다고 설명했습니다. [보도] ([Chilkat Valley News, Borough emails down due to cybersecurity incident (2026.12)](https://www.chilkatvalleynews.com/2026/12/14/borough-emails-down-due-to-cybersecurity-incident/))
- 찾아본 곳: Chilkat Valley News.

## 3. 재발 방지 점검 포인트

- **메일 서버 노출 줄이기:** 작은 지자체는 직접 운영하는 메일 서버를 클라우드 메일로 옮기거나 웹 접속을 VPN 뒤로 돌립니다.
- **메일 백업:** 서버를 다시 만들어도 최근 메일을 되살릴 수 있게 매일 별도 저장소에 백업합니다.

## 참고 자료

- Chilkat Valley News, Borough emails down due to cybersecurity incident (2026.12.14): https://www.chilkatvalleynews.com/2026/12/14/borough-emails-down-due-to-cybersecurity-incident/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
