# [사고 기록] CleverReach (뉴스레터 발송 SaaS, 독일)

> 한 줄 요약: 이용 기업 계정정보·비밀번호 해시·DKIM 키·토큰. 알려지지 않은 취약점으로 시스템 일부 접근.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1223-CLEVERREACH |
| 대상 | CleverReach (뉴스레터 발송 SaaS, 독일) |
| 구분 | 해외 |
| 발생일 | 12.22 |
| 공개일 | 12.23 |
| 유형 | 공급망 |
| 피해 | 이용 기업 계정정보·비밀번호 해시·DKIM 키·토큰 |
| 원인 | 알려지지 않은 취약점으로 시스템 일부 접근 |
| 피해 규모 | 큼 |
| 공격 비용 | 높음(추정) |
| 최초 침투 경로 (공격자 관점) | 웹·API 직접 공략 |
| 무너진 통제 (실무 관점) | 계정·키·세션 |
| ATT&CK 초기 침투 | T1190 Exploit Public-Facing Application (추정 매핑) |
| 근거 | [공식] |
| 기록 기준일 | 2026-12-31 |

## 1. 사건 개요

- 독일 뉴스레터 발송 서비스 CleverReach에 12.22 새벽 외부인이 침입했습니다. 06:02 발견해 06:52 차단했습니다. [공식]
- 이용 기업의 계정 이름·이메일·주소·전화번호·비밀번호 해시(bcrypt), DKIM 키, REST API용 OAuth 토큰이 유출됐고 일부는 수신자 이메일도 포함됩니다. 결제 정보는 제외됩니다. [공식]
- OAuth 토큰을 모두 폐기했고, 고객사에 비밀번호·DKIM 키 교체와 연동 재설정을 요청했습니다. [공식]
- 12.30: 오스트리아 브레겐츠시가 소식지 수신자 이메일이 유출됐을 수 있다고 알렸습니다. 일부 수신자에게 은행 정보를 노린 피싱이 있었습니다. 시는 비밀번호를 바꾸고 개인정보 당국에 신고했습니다. [보도]

## 2. 공격 기법

- 이전에 알려지지 않은 취약점을 이용해 시스템 일부에 짧은 시간 접근했습니다. [공식] ([CleverReach, Wichtige Informationen zu einem Sicherheitsvorfall (안내) (2026.12)](https://support.cleverreach.com/hc/de/articles/42002378710930))
- DKIM 키가 있으면 고객사 도메인으로 서명된 메일을 위조할 수 있습니다. [추정] ([CleverReach, Wichtige Informationen zu einem Sicherheitsvorfall (안내) (2026.12)](https://support.cleverreach.com/hc/de/articles/42002378710930))
- 찾아본 곳: CleverReach 안내.

## 3. 재발 방지 점검 포인트

- **키·토큰 교체:** 저장된 API 키·OAuth 토큰·서명 키 목록을 만들어 두고, 침해가 확인되면 전부 폐기 후 재발급합니다.
- **DKIM 키 교체:** 발송 대행사 침해 소식을 들으면 DNS의 DKIM 선택자를 바로 새 키로 바꾸고 옛 키를 지웁니다.
- **연동 즉시 차단:** 협력사 침해가 알려지면 API 키·연동 계정을 바로 끊고 재발급하는 절차와 담당자를 정해 둡니다.

## 참고 자료

- CleverReach, Wichtige Informationen zu einem Sicherheitsvorfall (안내) (2026.12.26): https://support.cleverreach.com/hc/de/articles/42002378710930
- VOL.AT, 브레겐츠시 사이버 공격 피해 (2026.12.30): https://www.vol.at/stadt-bregenz-ist-opfer-eines-cyberangriffs/11709875
- Der Standard, 브레겐츠시 사이버 공격 피해 (2026.12.30): https://www.derstandard.at/story/3000000356378/stadt-bregenz-opfer-eines-cyberangriffs

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
