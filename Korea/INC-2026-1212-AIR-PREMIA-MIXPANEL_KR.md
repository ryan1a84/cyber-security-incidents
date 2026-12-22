# [사고 기록] 에어프레미아 (믹스패널)

> 한 줄 요약: 조사 중, 이름·생년월일·연락처. 분석 SaaS 믹스패널 침해로 반출.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1212-AIR-PREMIA-MIXPANEL |
| 대상 | 에어프레미아 (믹스패널) |
| 구분 | 국내 |
| 발생일 | 11.26 |
| 공개일 | 12.12 |
| 유형 | 공급망(SaaS) |
| 피해 | 조사 중, 이름·생년월일·연락처 |
| 원인 | 분석 SaaS 믹스패널 침해로 반출 |
| 피해 규모 | 작음 |
| 공격 비용 | 중간 |
| 최초 침투 경로 (공격자 관점) | 협력사·클라우드 경유 |
| 무너진 통제 (실무 관점) | 협력사·클라우드 접근 |
| ATT&CK 초기 침투 | T1199 Trusted Relationship (추정 매핑) |
| 근거 | [공식] |
| 기록 기준일 | 2026-12-21 |

## 1. 사건 개요

- 웹·앱 이용 분석 SaaS 믹스패널이 11월 26일(UTC) 침해, 12월 9일 반출 통보를 받고 공지 [공식].
- 에어프레미아 자체 시스템 침해는 확인되지 않았습니다.
- 분석 도구에 이름·생년월일·전화번호까지 보낸 점이 피해 범위를 넓혔습니다 [추정].
- 11월 메타엠 상담 위탁사 건에 이어 보름 사이 두 번째 외부 업체 사고입니다.

### 연쇄 피해

- 12.12: 콘텐츠 플랫폼 라이키(운영사 티피씨)도 믹스패널 침해로 이용자 60명의 회원 식별번호·닉네임·성별·국가·성인 여부·가입 수단·광고 유입 경로·추정 접속 지역이 반출됐다고 안내했습니다. 반출 시점은 12.1, 믹스패널 보고서 수신은 12.10입니다. 이름·이메일·전화번호·비밀번호·결제정보는 포함되지 않았습니다. [보도]
- 12.10: 온라인 교육 플랫폼 탈잉도 믹스패널 침해로 회원 정보가 유출됐다고 공지했습니다. 비인가 접근 기간은 11.27~11.30이고, 12.11 공지를 고쳐 대상을 85명에서 101명으로 늘렸습니다. 항목은 이름·이메일·휴대전화·생년월일·성별·회사명·회원번호·접속 지역·운영체제·최종 로그인이며, 비밀번호·결제정보·주소는 빠졌습니다. 개인정보위에 신고했습니다. [보도]

## 2. 공격 기법

- 믹스패널 웹앱의 취약한 미디어 업로드 엔드포인트가 침투 지점이었습니다. [보도] ([Cybernews, Mixpanel investigates security breach (2026.12.7)](https://cybernews.com/security/mixpanel-security-incident-media-upload-vulnerability/))
- 취약점은 웹앱이 쓰는 서드파티 오픈소스 SW에 있었고, 회사는 CVE를 밝히지 않았습니다. [공식] ([BleepingComputer, Mixpanel discloses new security breach (2026.12.5)](https://bleepingcomputer.com/news/security/mixpanel-discloses-new-security-breach-impacting-customers))
- 11월 30일(UTC) 의심 활동을 발견해 악성 IP를 차단했고, 12월 1일 원인을 조치했습니다. [공식] ([에어프레미아 공지, 개인정보 유출 안내 (2026.12.10)](https://www.airpremia.com/a/ko/customer/notice/828))
- 믹스패널은 전 사용자 로그아웃, 내부 자격증명 교체, 연동 앱 OAuth 권한 회수를 했습니다. [공식] ([BleepingComputer, Mixpanel discloses new security breach (2026.12.5)](https://bleepingcomputer.com/news/security/mixpanel-discloses-new-security-breach-impacting-customers))
- export·query API의 프로젝트 시크릿 인증을 끄고 서비스 계정만 허용하도록 바꿨습니다. [공식] ([BleepingComputer, Mixpanel discloses new security breach (2026.12.5)](https://bleepingcomputer.com/news/security/mixpanel-discloses-new-security-breach-impacting-customers))
- 유출 대상 항목에 회원 정보 외 브라우저·접속 지역 등 이용 환경과 행동 데이터도 포함됐습니다. [공식] ([에어프레미아 공지, 개인정보 유출 안내 (2026.12.10)](https://www.airpremia.com/a/ko/customer/notice/828))

## 3. 재발 방지 점검 포인트

- **SaaS 연동 권한:** 믹스패널 프로젝트 시크릿을 교체하고 서비스 계정만 쓰게 합니다.
- **벤더 통보 기한:** 분석 SaaS와 침해 통보 기한을 계약에 넣습니다.
- **분석 도구 전송:** 이름·생년월일·연락처는 분석 SaaS로 보내지 않습니다.

## 참고 자료

- 데일리시큐, 에어프레미아 믹스패널 사고 (2026.12.12): https://www.dailysecu.com/news/articleView.html?idxno=210194
- Cybernews, Mixpanel investigates security breach (2026.12.7): https://cybernews.com/security/mixpanel-security-incident-media-upload-vulnerability/
- BleepingComputer, Mixpanel discloses new security breach (2026.12.5): https://bleepingcomputer.com/news/security/mixpanel-discloses-new-security-breach-impacting-customers
- 에어프레미아 공지, 개인정보 유출 안내 (2026.12.10): https://www.airpremia.com/a/ko/customer/notice/828
- 데일리시큐, 콘텐츠 플랫폼 라이키, 믹스패널 해킹 여파로 이용자 개인정보 유출 (2026.12.18): https://www.dailysecu.com/news/articleView.html?idxno=210335
- 데일리시큐, 탈잉, 외부 서비스 해킹으로 회원 101명 개인정보 유출 (2026.12.20): https://www.dailysecu.com/news/articleView.html?idxno=210375

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 2장·3.8·4.5
