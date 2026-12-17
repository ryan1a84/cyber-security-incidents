# [사고 기록] UNC6671 헬프데스크 보이스피싱 캠페인 (Point72 등 월가 헤지펀드, 미국)

> 한 줄 요약: IT 헬프데스크를 사칭한 전화로 SSO 계정을 털어 클라우드 데이터 탈취. 월가 헤지펀드 표적.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0806-HEDGEFUND-VISHING |
| 대상 | UNC6671 헬프데스크 보이스피싱 캠페인 (Point72 등 월가 헤지펀드, 미국) |
| 구분 | 해외 |
| 발생일 |  |
| 공개일 | 8.6 |
| 유형 | 계정 탈취 |
| 피해 | Point72 공격 확인, 고객 데이터 유출 증거 없음 |
| 원인 | IT 헬프데스크 사칭 전화로 SSO 자격증명·세션 탈취 |
| 피해 규모 | 중간 |
| 공격 비용 | 중간 |
| 최초 침투 경로 (공격자 관점) | 계정·키 사용 |
| 무너진 통제 (실무 관점) | 계정·키·세션 |
| ATT&CK 초기 침투 | T1078 (추정) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- Point72·Two Sigma·Millennium·Citadel 등 대형 헤지펀드와 사모펀드가 보이스피싱 공격 물결의 표적이 됐다고 8월 초 보도됐습니다 [보도].
- Point72는 투자자들에게 공격을 받았지만 고객 데이터 유출 증거는 없다고 알렸고, Two Sigma는 침입 시도를 막았다고 했습니다 [공식].
- 구글 위협 인텔리전스 그룹(GTIG)은 이 활동을 UNC6671로 추적하며, Mandiant가 침해된 조직 수십 곳의 대응을 돕고 있다고 했습니다 [보도].

## 2. 공격 기법

- 공격자는 직원 개인 휴대폰으로 전화해 회사 IT 헬프데스크를 사칭하고, 패스키 등록이나 MFA 설정 변경이 필요하다며 유사 도메인으로 유도했습니다. [보도] ([BleepingComputer, 헤지펀드 공격은 BlackFile 연계 UNC6671 소행 (2026.8)](https://bleepingcomputer.com/news/security/hedge-fund-cyberattacks-tied-to-blackfile-linked-unc6671-extortion-group))
- 유사 도메인엔 중간자(AitM) 피싱 키트가 있어 자격증명과 세션 쿠키를 실시간으로 가로챘습니다. [보도] ([BleepingComputer, 헤지펀드 공격은 BlackFile 연계 UNC6671 소행 (2026.8)](https://bleepingcomputer.com/news/security/hedge-fund-cyberattacks-tied-to-blackfile-linked-unc6671-extortion-group))
- 탈취한 Microsoft 365·Okta SSO 계정으로 대시보드에 들어가 연결된 클라우드 서비스 전부에서 자동화 도구로 데이터를 빼냈고, 보안 경보·비밀번호 재설정 메일은 지웠습니다. [보도] ([BleepingComputer, 헤지펀드 공격은 BlackFile 연계 UNC6671 소행 (2026.8)](https://bleepingcomputer.com/news/security/hedge-fund-cyberattacks-tied-to-blackfile-linked-unc6671-extortion-group))
- UNC6671은 BlackFile 이름으로 활동했고 지금은 Redact·Pink·Helix·Falcon 이름으로 협박하며, 2026년 1~5월 1,060만 달러 이상을 받았다고 GTIG가 밝혔습니다. [보도] ([BleepingComputer, 헤지펀드 공격은 BlackFile 연계 UNC6671 소행 (2026.8)](https://bleepingcomputer.com/news/security/hedge-fund-cyberattacks-tied-to-blackfile-linked-unc6671-extortion-group))

## 3. 재발 방지 점검 포인트

- **헬프데스크 사칭:** MFA·패스키 재등록은 헬프데스크 전화로 시작하지 않게 하고, 직원이 사내 포털에서 직접 하게 합니다.
- **더 일찍 잡기:** SSO에서 새 기기 MFA 등록 직후 여러 SaaS 대량 다운로드가 이어지면 바로 세션을 끊습니다.
- **피해 줄이기:** 피싱에 강한 FIDO2 인증으로 바꾸고, 메일함 규칙·경보 메일 삭제를 탐지합니다.

## 참고 자료

- BleepingComputer, Hedge fund cyberattacks tied to BlackFile-linked UNC6671 extortion group (2026.8.6): https://bleepingcomputer.com/news/security/hedge-fund-cyberattacks-tied-to-blackfile-linked-unc6671-extortion-group

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
