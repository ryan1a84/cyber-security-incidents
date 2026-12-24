# [사고 기록] 한국전력

> 한 줄 요약: 152만 명, 주민번호·계좌 포함. 외부 침입, 경로 조사 중.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1120-KEPCO |
| 대상 | 한국전력 |
| 구분 | 국내 |
| 발생일 | 11.19 |
| 공개일 | 11.20 |
| 유형 | 웹 서비스 침입 |
| 피해 | 152만 명, 주민번호·계좌 포함 |
| 원인 | 외부 침입, 경로 조사 중 |
| 피해 규모 | 큼 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 웹·API 직접 공략 (추정) |
| 무너진 통제 (실무 관점) | 인증·인가 (추정) |
| ATT&CK 초기 침투 | T1190 Exploit Public-Facing Application (추정 매핑) |
| 근거 | [공식] |
| 기록 기준일 | 2026-12-25 |

## 1. 사건 개요

- 경로와 수법은 국정원과 기후부 사이버안전센터가 조사 중입니다 [공식].
- 2026년 4~7월: 외부 진단에서 '심각' 취약점 41건(중복 제외)이 나왔고, 한전은 사고 전에 모두 조치했다고 밝혔습니다 [보도].
- 11월 19일: 전자조달(SRM) 유출을 다크웹 판매글과 해커의 영문 이메일로 알게 됐고, 샘플을 받아 검증했습니다. 해커는 금전을 요구하지 않았습니다 [보도].
- 11월 20일: 한전ON 유출을 서버 과부하 같은 이상 접속으로 인지했습니다 [보도].

### 연쇄 피해·후속 공지

- 10.4: 한전은 10.1 국정원 통보로 직원 약 2만 4천 명의 이름·소속·전화번호가 외부(홍콩 소재 민간 클라우드) 웹페이지에 올라온 사실을 공개했고, 10.23 퇴직자·협력사 직원 약 1.1만 명이 더해져 35,528명(재직자 400명은 출입시스템 안면인식 코드 포함)으로 늘었습니다. 원인은 해킹·협력사 유출 가능성을 두고 조사 중입니다. [보도]
- 11.19: 'Noiem' 계정이 다크포럼스에 한전 외부 이용자 59만 2,585건·내부 이용자 4만 8,697건과 공급업체·입찰 자료를 확보했다고 주장했고, 한전은 같은 날 해커의 정보 탈취 통보 메일을 받았으며 20일 샘플 데이터를 확인했습니다. [보도]
- 12.23: 한전이 11.19 유출분에 군 관련 파일 466건이 있고, 이 중 6건은 비공개 군사자료라고 밝혔습니다. 공군과 함께하는 전력사업의 수전설비 배치도 5건과 전기설비 설계도 1건입니다. 11.24에는 공개 자료라고 했습니다. [보도]

## 2. 공격 기법

- 11월 19일 'Noiem'이라는 공격자가 해커 포럼에 판매글을 올렸습니다. [주장] ([BleepingComputer, KEPCO confirms data breach impacting 1.5 million (2026.11)](https://www.bleepingcomputer.com/news/security/south-koreas-power-giant-kepco-confirms-data-breach-impacting-15-million/))
- 게시글은 공급업체 95만 건과 군·정부 조달 자료까지 확보했다고 주장했습니다. [주장] ([YTN, 해외 해킹사이트 게시글…해커 '한전 정보 유출' (2026.11.24)](https://www.ytn.co.kr/_ln/0102_202611241912016429))
- 11월 23일 텔레그램에서 건당 500원 판매글이 나왔고, 판매자는 조달시스템은 별도 팀 소행이라 주장했습니다. [주장] ([CyberDelegate, KEPCO records listed on Telegram for 500 won each (2026.11)](https://www.cyberdelegate.com/kepco-data-breach-over-1-5-million-records-listed-on-telegram-for-500-won-each.md))
- 한전은 AI 등 고도화된 기술을 쓴 공격이라고만 설명했습니다. [공식] ([BleepingComputer, KEPCO confirms data breach impacting 1.5 million (2026.11)](https://www.bleepingcomputer.com/news/security/south-koreas-power-giant-kepco-confirms-data-breach-impacting-15-million/))
- 사전 진단에서 전자조달시스템 '심각' 취약점 2건이 나와 즉시 조치했다고 밝혔습니다. [공식] ([비즈한국, 한전 보안진단 취약점 (2026.11.27)](https://bizhankook.com/articles/kepco-data-breach-vulnerability.html))
- 10월에도 현직·퇴직·협력사 인력 3.5만 명 연락처가 따로 유출돼 수사 의뢰됐습니다. [보도] ([리포테라, 국민 152만명 정보 줄줄 샜다 (2026.11.23)](https://www.reportera.co.kr/news/kepco-personal-data-breach-1-5-million-accounts/))

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 전자조달(SRM)과 한전ON의 외부 공개 화면과 계정 인증부터 점검합니다.
- **판매글 감시:** 다크웹·텔레그램 판매글에 자사 자료가 오르는지 상시 확인합니다.

## 참고 자료

- 바이라인네트워크, 한전 152만 명 유출 (2026.11.22): https://byline.network/2026/11/22-629/
- YTN, 한전 해커 이메일 (2026.11.24): https://www.ytn.co.kr/_ln/0102_202611241912016429
- 비즈한국, 한전 보안진단 취약점 (2026.11.27): https://bizhankook.com/articles/kepco-data-breach-vulnerability.html
- BleepingComputer, KEPCO confirms data breach impacting 1.5 million (2026.11): https://www.bleepingcomputer.com/news/security/south-koreas-power-giant-kepco-confirms-data-breach-impacting-15-million/
- CyberDelegate, KEPCO records listed on Telegram for 500 won each (2026.11): https://www.cyberdelegate.com/kepco-data-breach-over-1-5-million-records-listed-on-telegram-for-500-won-each.md
- 리포테라, 국민 152만명 정보 줄줄 샜다 (2026.11.23): https://www.reportera.co.kr/news/kepco-personal-data-breach-1-5-million-accounts/
- YTN, 한국전력공사 전체 직원 개인정보 외부 노출 (2026.10.4): https://www.ytn.co.kr/_ln/0102_202610042213417353
- 세계일보, 한전 직원 정보 홍콩 서버서 발견·외부 해킹 무게 (2026.10.11): https://www.segye.com/newsView/20261011511992
- SBS Biz, 한전, 개인정보 유출 1만1천명 추가 확인 (2026.10.23): https://biz.sbs.co.kr/amp/article/20000341728
- 아주경제, 김동철 한전 사장 개인정보 유출 사과 (2026.10.19): https://ajunews.com/view/20261019111801292
- 데일리시큐, [단독] 다크웹에 '한전 개인정보·입찰자료 확보' 주장…전자조달시스템 SRM 관련 가능성 조사 필요 (2026.11.20): https://www.dailysecu.com/news/articleView.html?idxno=209634
- 데일리시큐, [단독 후속2] 개인정보위, 한전 152만 명 개인정보 유출 조사 착수…한국전력 "19일 해커로부터 협박 이메일 수신" 인정 (2026.11.23): https://www.dailysecu.com/news/articleView.html?idxno=209678
- 주간한국, 한전 “해킹으로 비공개 군사자료 6건 유출” (2026.12.23): https://weekly.hankooki.com/news/articleView.html?idxno=7200422
- 녹색경제신문, 공개 자료라던 한전, 29일 만에 비공개 군사정보 유출 인정 (2026.12.24): https://greened.kr/news/articleView.html?idxno=358522

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 2장·3.8·4.5
