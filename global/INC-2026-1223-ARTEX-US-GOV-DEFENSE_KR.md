# [사고 기록] ARTEX AI 에이전트의 미국 정부·방산 협력사 침투 (미국)

> 한 줄 요약: 정부기관 51곳 표적, 방산 협력사 등 침투·12GB 반출. AI 에이전트가 노출 업로드 기능·NemesIIS 등 자동 악용.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1223-ARTEX-US-GOV-DEFENSE |
| 대상 | ARTEX AI 에이전트의 미국 정부·방산 협력사 침투 (미국) |
| 구분 | 해외 |
| 발생일 | 미공개 |
| 공개일 | 12.23 |
| 유형 | 침해 캠페인 |
| 피해 | 정부기관 51곳 표적, 방산 협력사 등 침투·12GB 반출 |
| 원인 | AI 에이전트가 노출 업로드 기능·NemesIIS 등 자동 악용 |
| 피해 규모 | 큼 |
| 공격 비용 | 낮음 |
| 최초 침투 경로 (공격자 관점) | 웹·API 직접 공략 |
| 무너진 통제 (실무 관점) | 패치 |
| ATT&CK 초기 침투 | T1190 Exploit Public-Facing Application (추정 매핑) |
| 근거 | [보도] |
| 기록 기준일 | 2026-12-27 |

## 1. 사건 개요

- 보안업체 SOCRadar가 인터넷에 노출된 공격자 서버 5대에서 AI 에이전트 작업 기록과 탈취 데이터를 찾아 공개했습니다. 캠페인 5개가 미국 정부기관 51곳을 탐색하거나 공격했고 방산 협력사에 침투했습니다. [보도]
- 총기 제조사 한 곳에서 백업 등 12GB가 반출됐고, 방산 협력사 3곳에서는 코드가 실행됐습니다. 외교 담당 연방 부처에서는 파일 1,221개가 빠져나갔습니다. [보도]
- SOCRadar는 특정 국가가 지휘했다는 증거는 없다고 했습니다. [보도]

## 2. 공격 기법

- 사람이 표적을 고르면 ARTEX와 변형판(AntiFox, ARTEX MX, SHRIKE)의 AI 에이전트가 스캔, 취약점 공격, 결과 정리까지 처리했습니다. [보도] ([CyberScoop, Exposed servers reveal how AI agents are going after the US government (2026.12)](https://cyberscoop.com/exposed-servers-artex-ai-agents-target-us-government-defense-suppliers/))
- 외부에 열린 파일 업로드 기능으로 DB 전체를 덤프했고, 외교 담당 부처에는 NemesIIS로 웹셸을 심어 DB 서버 관리자 권한까지 얻었습니다. [보도] ([CyberScoop, Exposed servers reveal how AI agents are going after the US government (2026.12)](https://cyberscoop.com/exposed-servers-artex-ai-agents-target-us-government-defense-suppliers/))
- 국방부 개발 플랫폼에는 공군 대령 등 가짜 신분으로 가입해 MFA를 등록하고 접근 토큰을 받았지만 권한은 낮은 수준에 그쳤습니다. [보도] ([CyberScoop, Exposed servers reveal how AI agents are going after the US government (2026.12)](https://cyberscoop.com/exposed-servers-artex-ai-agents-target-us-government-defense-suppliers/))
- 찾아본 곳: CyberScoop, SOCRadar·Infrawatch 분석 인용 보도.

## 3. 재발 방지 점검 포인트

- **협력사 외부 노출 점검:** 발주기관 데이터를 가진 협력사의 파일 업로드, 백업 폴더, 테스트 서버 노출을 주기적으로 스캔합니다.
- **자가 가입 신원 확인:** 개발 플랫폼의 자가 가입은 소속 확인이 끝나기 전에 토큰을 발급하지 않습니다.
- **자동화 속도 대응:** 짧은 시간에 여러 취약점을 연달아 시도하는 접속은 IP가 아니라 행위 기준으로 차단합니다.

## 참고 자료

- CyberScoop, Exposed servers reveal how AI agents are going after the US government (2026.12.24): https://cyberscoop.com/exposed-servers-artex-ai-agents-target-us-government-defense-suppliers/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
