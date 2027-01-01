# [사고 기록] KDDI ISP 사업자용 메일 시스템 (@nifty·BIGLOBE·J:COM 등, 일본)

> 한 줄 요약: 최대 1,422만 건 메일 주소·비밀번호. 메일 시스템 내 제3자 소프트웨어 취약점 악용.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0623-KDDI-ISP-MAIL |
| 대상 | KDDI ISP 사업자용 메일 시스템 (@nifty·BIGLOBE·J:COM 등, 일본) |
| 구분 | 해외 |
| 발생일 | 6.17 |
| 공개일 | 6.23 |
| 유형 | 정보 유출 |
| 피해 | 최대 1,422만 건 메일 주소·비밀번호 |
| 원인 | 메일 시스템 내 제3자 소프트웨어 취약점 악용 |
| 피해 규모 | 큼 |
| 공격 비용 | 낮음(추정) |
| 최초 침투 경로 (공격자 관점) | 웹·API 직접 공략 |
| 무너진 통제 (실무 관점) | 패치 (추정) |
| ATT&CK 초기 침투 | T1190 Exploit Public-Facing Application (추정 매핑) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- KDDI가 여러 ISP에 제공하는 메일 시스템이 뚫려 메일 주소·비밀번호 최대 1,422만 건이 나갔을 수 있습니다 [공식].
- @nifty·BIGLOBE·J:COM 등 여러 ISP 가입자가 한꺼번에 영향을 받은 연쇄 사고입니다 [공식].
- 해지·장기 미사용 계정 자격증명까지 남아 있었습니다 [공식].

## 2. 공격 기법

- 6월 17일 무단 접근을 확인해 같은 날 시스템에 대책을 적용했고, ISP에 차례로 알린 뒤 6월 23일 공개했습니다. [공식] ([Impress Watch, KDDI ISP 사업자용 메일 시스템 불법 접근 발표 (2026.6)](https://www.watch.impress.co.jp/docs/news/2119358.html))
- 시스템에 쓰인 제3자 소프트웨어의 취약점을 노렸고, 소프트웨어 이름은 밝히지 않았습니다. [공식] ([Impress Watch, KDDI ISP 사업자용 메일 시스템 불법 접근 발표 (2026.6)](https://www.watch.impress.co.jp/docs/news/2119358.html))
- 영향 서비스는 @nifty·BIGLOBE 메일, J:COM NET, 피카라(STNet), 코뮤파(중부텔레콤), CPI 렌털 서버 메일 등입니다. [공식] ([Impress Watch, KDDI ISP 사업자용 메일 시스템 불법 접근 발표 (2026.6)](https://www.watch.impress.co.jp/docs/news/2119358.html))
- 해지·장기 미사용 계정을 포함해 메일 주소·비밀번호 최대 1,422만 건이 제3자에게 넘어갔을 수 있습니다. [공식] ([ScanNetSecurity, KDDI ISP 사업자용 메일 시스템 불법 접근, 최대 1,422만 건 유출 가능성 (2026.6)](https://scan.netsecurity.ne.jp/article/2026/06/25/55573.html))
- 비밀번호 저장 방식(해시 여부)은 공개되지 않았습니다. [보도] ([Impress Watch, KDDI ISP 사업자용 메일 시스템 불법 접근 발표 (2026.6)](https://www.watch.impress.co.jp/docs/news/2119358.html))

## 3. 재발 방지 점검 포인트

- **위탁 메일 플랫폼:** 메일 시스템에 들어간 상용 소프트웨어 목록과 패치 상태를 플랫폼 운영사에서 받아 확인합니다. (추정 경로 기준)
- **비밀번호 저장:** 메일 비밀번호는 복호화할 수 없는 해시로만 두고, 해지 계정 자격증명은 지웁니다.
- **연쇄 통보:** 플랫폼 사고 때 이용 ISP가 같은 날 비밀번호 강제 변경을 걸 수 있게 절차를 맞춥니다.

## 참고 자료

- Impress Watch, KDDI ISP 사업자용 메일 시스템 불법 접근 발표 (2026.6.23): https://www.watch.impress.co.jp/docs/news/2119358.html
- ScanNetSecurity, KDDI ISP 사업자용 메일 시스템 불법 접근, 최대 1,422만 건 유출 가능성 (2026.6.25): https://scan.netsecurity.ne.jp/article/2026/06/25/55573.html

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
