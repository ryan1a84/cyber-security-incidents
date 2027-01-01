# [사고 기록] 금융권 16개사

> 한 줄 요약: 약 10만 건. 본인확인 우회·테스트 페이지 등(3.2).

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1014-FINANCE-16 |
| 대상 | 금융권 16개사 |
| 구분 | 국내 |
| 발생일 | 9월 말 |
| 공개일 | 10.14 |
| 유형 | 외부 노출 페이지 |
| 피해 | 약 10만 건 |
| 원인 | 본인확인 우회·테스트 페이지 등(3.2) |
| 피해 규모 | 큼 |
| 공격 비용 | 낮음 |
| 최초 침투 경로 (공격자 관점) | 웹·API 직접 공략 |
| 무너진 통제 (실무 관점) | 인증·인가 |
| ATT&CK 초기 침투 | T1190 Exploit Public-Facing Application (추정 매핑) |
| 근거 | [공식·보도] |
| 기록 기준일 | 2026-12-19 |

## 1. 사건 개요

- 공통점은 핵심 계정계가 아니라 관리가 느슨한 외부 노출 지점입니다 [보도].
- 신한은행: 대출모집인 조회 서비스의 통신 구조를 분석해 본인확인을 우회한 뒤 고객 식별값을 바꿔가며 반복 조회했습니다(IDOR형).
- 산은캐피탈: 운영 오픈 뒤에도 무인증 개발 테스트 페이지가 남아 있었습니다.
- 부산은행: 세션 검증이 약한 페이지가 뚫렸습니다.
- 현대캐피탈: 비로그인 모집인 조회 페이지가 뚫렸습니다.
- 예가람저축은행: 10년 넘은 미패치 Redis가 원인이었습니다.

### 연쇄 피해·후속 공지

- 9.29: 16개사 중 온투업체 모우다는 9.27 외부 침입으로 회원·간편대출 신청자의 성명·휴대전화·대출 신청 여부·KCB 신용점수·연소득 등이 유출됐을 수 있다고 공지했고, 10.20 보도로 웹페이지 보안 취약점을 통한 접근과 잠정 약 18,900명 규모가 알려졌습니다. [보도]
- 9.29: 온투업체 PFCT가 9.27 새벽 3시 30분께 외부의 전자적 침해로 이용자 302명의 이름·주민번호·전화번호가 유출됐다고 공지했습니다. 회사는 차단 후에도 침입 시도가 이어져 AI 활용 공격으로 추정했습니다. [보도]
- 9.30: 신한은행이 대출 모집용 웹 서비스에서 고객정보 일부 유출을 확인해 홈페이지에 사과 팝업과 유출 조회 서비스를 열었고, 10.1 금감원이 긴급 현장조사에 착수했습니다. [보도]
- 10.1: 신한은행도 외부에서 인증을 우회하는 비정상 방법으로 대출 모집용 웹 서비스에 접근해 고객 약 2만5천여 명의 이름·전화번호·연소득·산출한도(주민번호 66건·CI 97건 포함)가 유출됐다고 밝히고 서비스 중단·외부 IP 차단·보안패치를 했습니다. 슈퍼SOL·땡겨요와는 무관하다고 했습니다. [보도]
- 10.2: BNK부산은행도 세션 검증이 미흡한 웹페이지가 공격받아 외주 개발직원 11명의 이름·전화번호·생년월일·이메일이 노출됐다고 밝혔습니다. 직원용 모바일 영업지원 시스템 등을 노린 공격으로 봤고, 일반 고객 유출은 없다고 했습니다. [보도]
- 10.2: KB국민은행이 직원용 모바일 업무지원 시스템에 외부 비정상 접근이 있었고 고객 119명의 이름·연락처·주소·암호화 주민번호 등이 유출됐다고 밝혔습니다. 10.26에는 기존 침해 기록을 재검증해 고객 1,631명·임직원 460명을 추가 확인, 총 2,210명으로 늘었다고 정정했습니다(새로운 공격은 아니라고 설명). [보도]
- 10.2: 하나은행도 고객 89명의 개인정보 유출이 확인됐다고 보도됐습니다. 같은 날 5대 은행 모두 공격받았고, 우리·NH농협은 유출 여부가 나오지 않았습니다. [보도]
- 10.3: 웰컴저축은행이 내부 점검 중 법인 고객 정보 해킹을 발견해 당국에 신고했습니다. 법인명·담당자명·이메일·전화번호 최대 약 2,200건 유출로 추정하며 경로는 조사 중이라고 했습니다. [보도]
- 10.7: 크라우드스트라이크는 9월 말~10월 초 한국 금융기관을 노린 공격자 서버에서 AI 침투 테스트 도구 ARTEX와 클로드 코드 세션 기록을 확보했고, 공격자가 유출 데이터 판매처를 AI에 물은 대화도 확인했다고 밝혔습니다. 중국어 사용자·금전 목적일 가능성을 중간 신뢰도로 평가했습니다. [보도]
- 10.13: 새마을금고(중앙회)는 해킹 공격으로 고객 400명대의 이름·주소·주민등록번호 등 일부 정보 유출을 확인해 금융당국에 신고했습니다. 해외 IP를 차단했지만 새 IP 수십 개로 다시 공격받았다고 전해졌습니다. [보도]
- 10.16: OK저축은행은 10.12 대출신청 웹페이지 비정상 접속(250명)에 이어 10.15 03:32~07:34 모바일 수신서비스 페이지 공격으로 268명이 추가돼 최종 518명(이름·계좌번호·상품명·잔액·이율·최종거래일)이 유출됐다고 밝혔습니다. [보도]

## 2. 상세 분석 (3.2 금융권 16개사 외곽 시스템 침해)

- 핵심망이 아니라 대출모집인 페이지, 개발 테스트 페이지, 직원용 업무지원 시스템처럼 관리가 느슨한 외부 노출 지점이 뚫렸습니다.
- **인지 지연 [보도]:**
  - 현대캐피탈: 24분 공격을 5일 뒤 금융보안원의 공격 IP 통보로 인지
  - 예가람저축은행: 14일 뒤 인지
  - 하나은행: 10시간 36분 동안 접근 지속
- 금감원이 555개사를 긴급 점검한 결과 130곳에서 보안 패치 누락, 지원 종료 시스템 방치, 24시간 보안관제 부재, 외부 노출 시스템 인증 누락이 나왔습니다.
- 다중 인증(MFA)만 있었어도 상당수를 막았을 것이라는 분석입니다.

## 3. 공격 기법

- 공격 도구는 중국산 오픈소스 에이전트형 모의해킹 도구 ARTEX였습니다. [추정] ([CrowdStrike, Unknown Threat Actor Uses AI-Driven ARTEX to Target South Korean Finance (2026.10.7)](https://www.crowdstrike.com/en-us/blog/unknown-threat-actor-uses-artex-to-target-south-korean-finance/))
- ARTEX는 DeepSeek을 주 LLM으로 쓰고 Claude Code·Grok·GLM 세션을 병행했습니다. [추정] ([CrowdStrike, Unknown Threat Actor Uses AI-Driven ARTEX to Target South Korean Finance (2026.10.7)](https://www.crowdstrike.com/en-us/blog/unknown-threat-actor-uses-artex-to-target-south-korean-finance/))
- 한 은행은 모집인용 대출 진행 조회 서비스, 다른 은행은 직원 모바일 업무지원 시스템이 뚫렸습니다. [보도] ([CrowdStrike, Unknown Threat Actor Uses AI-Driven ARTEX to Target South Korean Finance (2026.10.7)](https://www.crowdstrike.com/en-us/blog/unknown-threat-actor-uses-artex-to-target-south-korean-finance/))
- 공격자 서버의 열린 디렉터리에서 세션 기록·설정·메모리 파일이 노출됐습니다. [추정] ([CrowdStrike, Unknown Threat Actor Uses AI-Driven ARTEX to Target South Korean Finance (2026.10.7)](https://www.crowdstrike.com/en-us/blog/unknown-threat-actor-uses-artex-to-target-south-korean-finance/))
- Recorded Future는 행위자를 TAG-217로 추적하며 8월 17일부터 인프라 시험·스캔을 했다고 봤습니다. [추정] ([Recorded Future, TAG-217 Targets South Korean Financial Services with ARTEX](https://www.recordedfuture.com/blog/tag-217-artex-south-korean-banks))
- 두 업체 모두 금전 목적의 중국어 사용자로 보되 특정 그룹으로 귀속하지 않았습니다. [추정] ([Recorded Future, TAG-217 Targets South Korean Financial Services with ARTEX](https://www.recordedfuture.com/blog/tag-217-artex-south-korean-banks))
- 심층 분석: [deep/INC-2026-1014-FINANCE-16_DEEP_KR.md](../../deep/2026/INC-2026-1014-FINANCE-16_DEEP_KR.md)

## 4. 재발 방지 점검 포인트

- **모집인 조회 서비스:** 본인확인을 마친 고객만 조회되게 서버에서 검증합니다.
- **개발 테스트 페이지:** 운영 오픈 전에 무인증 테스트 페이지를 지웁니다.
- **외부 노출 페이지:** 고객 식별값을 바꿔 가는 반복 조회를 실시간 탐지합니다.
- 개발·운영·경영별 권고: [심층 분석 6장](../../deep/2026/INC-2026-1014-FINANCE-16_DEEP_KR.md#6-탐지재발-방지-권고)

## 참고 자료

- 브릿지경제, 금융권 '옆문' 해킹 (2026.10.25): https://viva100.com/article/20261021501327
- Recorded Future, TAG-217의 국내 금융권 ARTEX 공격: https://www.recordedfuture.com/blog/tag-217-artex-south-korean-banks
- CrowdStrike, Unknown Threat Actor Uses AI-Driven ARTEX to Target South Korean Finance (2026.10.7): https://www.crowdstrike.com/en-us/blog/unknown-threat-actor-uses-artex-to-target-south-korean-finance/
- 파이낸셜뉴스, 온투업도 뚫렸다...PFCT·모우다 정보 유출 (2026.10.4): https://www.fnnews.com/news/202610041813000672
- 파이낸셜뉴스, 모우다·PFCT 침해사고 관련 보도 (2026.10.20): https://www.fnnews.com/news/202610201517053927
- 아이뉴스24, 웰컴저축銀 법인고객 정보 2000여건 유출…온투업 2곳도 뚫렸다 (2026.10.4): https://inews24.com/view/2011741
- 머니투데이(서플 전재), 추석 연휴에 털린 모우다·PFCT… 온투업권까지 퍼진 AI 공격 (2026.10.4): https://supple.kr/news/cmutm5s8e000mzhh0bha78hhs
- 데일리시큐, 신한은행 고객정보 일부 유출…금감원 긴급 현장조사 착수 (2026.10.1): https://www.dailysecu.com/news/articleView.html?idxno=208667
- 데일리시큐, 신한은행 인증 우회로 2만5천여 명 정보유출 확인…슈퍼SOL·땡겨요와는 무관 (2026.10.1): https://www.dailysecu.com/news/articleView.html?idxno=208680
- 머니투데이방송, BNK부산은행도 해킹 피해…외주 직원 11명 개인정보 유출 (2026.10.2): https://news.mtn.co.kr/news-detail/2026100218194990987
- CEO스코어데일리, 저축은행·상호금융·가상자산까지 피해 16곳…개인정보 유출 약 10만건 (2026.10.15): https://ceoscoredaily.com/page/view/2026101515474424788
- 아이뉴스24, 신한·KB, 고객 앱 아닌 업무망서 뚫렸다…은행권 '보안 비상' (2026.10.2): https://inews24.com/view/2011536
- 머니투데이방송, KB국민은행, 개인정보 유출 119명→2210명…당초 발표보다 18배↑ (2026.10.26): https://news.mtn.co.kr/article/2026102620431848443
- 데일리시큐, [이슈 분석] 한국 금융사 공격 서버서 ‘ARTEX·AI 대화 기록’ 발견…해커, 유출정보 판매처도 물었다 (2026.10.8): https://www.dailysecu.com/news/articleView.html?idxno=208781
- SBS Biz, 새마을금고, 400명대 정보 유출 확인 당국에 신고 (2026.10.13): https://biz.sbs.co.kr/amp/article/20000339707
- 데일리안, 금융권 해킹 피해 16개사로 확대…개인정보 10만건 유출 (2026.10.14): https://www.dailian.co.kr/news/view/1701491/
- SBS Biz, OK저축은행 "해킹 정보 유출 최종 518명"…2배 이상 증가 (2026.10.16): https://biz.sbs.co.kr/amp/article/20000340489
- SBS Biz, 하루 만에 또…신한 이어 국민·하나도 고객 정보 털렸다 (2026.10.2): https://biz.sbs.co.kr/article/20000338176
- SBS Biz, 5대 은행 모두 공격받았다…사상 초유 AI 해킹 공포 (2026.10.2): https://biz.sbs.co.kr/article/20000338192

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 2장·3.8·4.5
