# [사고 기록] 미국 법무부 (비상연락 시스템, 미국)

> 한 줄 요약: 직원 전화번호·문자 내역 접근 정황, 시스템 중단. NemesIIS(CVE-2026-142748) 무인증 원격 코드 실행 악용.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1216-US-DOJ-EMERGENCY-COMMS |
| 대상 | 미국 법무부 (비상연락 시스템, 미국) |
| 구분 | 해외 |
| 발생일 | 미공개 |
| 공개일 | 12.16 |
| 유형 | 무단 접근 |
| 피해 | 직원 전화번호·문자 내역 접근 정황, 시스템 중단 |
| 원인 | NemesIIS(CVE-2026-142748) 무인증 원격 코드 실행 악용 |
| 피해 규모 | 중간 |
| 공격 비용 | 낮음 |
| 최초 침투 경로 (공격자 관점) | 웹·API 직접 공략 |
| 무너진 통제 (실무 관점) | 패치 |
| ATT&CK 초기 침투 | T1190 Exploit Public-Facing Application (추정 매핑) |
| 근거 | [보도] |
| 기록 기준일 | 2026-12-27 |

## 1. 사건 개요

- 미국 법무부는 비상시 직원에게 알림을 보내는 비상연락 시스템이 침해된 사실을 12월 16일 확인하고 시스템을 내렸습니다. [보도]
- 노출된 공격자 로그에는 공무원 전화번호와 문자 내역이 든 것으로 보이는 데이터베이스 접근 기록이 있었습니다. 법무부는 폐기 중이던 구형 시스템이며 큰 서비스 차질은 없었다고 설명했습니다. [보도]
- 같은 공격 흐름에서 NASA, 에너지부, 국립공원관리청, 특허상표청 등 미국 정부기관 약 80곳이 피해를 봤다고 Reuters가 전했습니다. [보도]

## 2. 공격 기법

- 공격자는 Microsoft IIS의 구형 ASP.NET에 있는 NemesIIS(CVE-2026-142748)를 악용했습니다. 인증 없이 악성 HTTP 요청 한 번으로 코드를 실행할 수 있고, 12월 8일 패치가 나온 뒤 공격에 쓰였습니다. [보도] ([BleepingComputer, US Justice Department confirms cyberattack amid AI hacking wave (2026.12)](https://www.bleepingcomputer.com/news/security/us-justice-department-confirms-cyberattack-amid-ai-hacking-wave/))
- 보안업체 Gambit Security는 공격자가 실수로 노출한 AI 침투 테스트 도구 ARTEX의 로그에서 침해를 찾아 법무부에 알렸습니다. [보도] ([BleepingComputer, US Justice Department confirms cyberattack amid AI hacking wave (2026.12)](https://www.bleepingcomputer.com/news/security/us-justice-department-confirms-cyberattack-amid-ai-hacking-wave/))
- 찾아본 곳: BleepingComputer.

## 3. 재발 방지 점검 포인트

- **폐기 예정 시스템 정리:** 퇴역 중인 구형 시스템도 외부 접속을 먼저 끊고, 남겨 둘 때는 현역 시스템과 같은 기한으로 패치합니다.
- **NemesIIS 점검:** IIS 서버에 12월 8일 패치를 적용하고, 적용 전 기간의 웹셸과 SYSTEM 권한 실행 흔적을 찾습니다.

## 참고 자료

- BleepingComputer, US Justice Department confirms cyberattack amid AI hacking wave (2026.12.16): https://www.bleepingcomputer.com/news/security/us-justice-department-confirms-cyberattack-amid-ai-hacking-wave/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
