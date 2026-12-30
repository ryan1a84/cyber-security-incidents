# [사고 기록] DarkSword iOS 익스플로잇 체인 (사우디·튀르키예·말레이시아·우크라이나)

> 한 줄 요약: 국가 배후·상용 감시업체가 웹페이지 방문으로 감염되는 iPhone 익스플로잇 체인으로 4개국 사용자 정보를 탈취.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0318-DARKSWORD-IOS |
| 대상 | DarkSword iOS 익스플로잇 체인 (사우디·튀르키예·말레이시아·우크라이나) |
| 구분 | 해외 |
| 발생일 | 2025.11 |
| 공개일 | 3.18 |
| 유형 | 모바일 정보 탈취 |
| 피해 | iOS 18.4~18.7 기기에서 메시지·키체인·지갑 정보 탈취 |
| 원인 | Safari 경유 6개 취약점 체인(제로데이 3개), 워터링홀 |
| 피해 규모 | 큼 |
| 공격 비용 | 높음 |
| 최초 침투 경로 (공격자 관점) | 웹·API 직접 공략 |
| 무너진 통제 (실무 관점) | 패치 |
| ATT&CK 초기 침투 | T1189 Drive-by Compromise (추정) |
| 근거 | [국외(공식)] |
| 기록 기준일 | 2026-12-30 |

## 1. 사건 개요

- 구글 위협 인텔리전스 그룹(GTIG)이 3월 18일 iOS 익스플로잇 체인 DarkSword를 공개했습니다 [공식].
- 최소 3개 조직(UNC6748, 튀르키예 감시업체 PARS Defense, 러시아 추정 UNC6353)이 2025년 11월부터 사우디·튀르키예·말레이시아·우크라이나 사용자를 노렸습니다 [공식].

## 2. 공격 기법

- 체인은 취약점 6개로 이뤄졌고, 이 중 CVE-2026-20700(dyld PAC 우회)·CVE-2025-43529(JavaScriptCore)·CVE-2025-14174(ANGLE)가 제로데이로 쓰였습니다. [공식] ([Google Threat Intelligence Group, DarkSword iOS 익스플로잇 체인 분석 (2026.3)](https://cloud.google.com/blog/topics/threat-intelligence/darksword-ios-exploit-chain))
- 나머지 셋은 이미 패치된 결함인 CVE-2025-31277(JavaScriptCore)·CVE-2025-43510·CVE-2025-43520(iOS 커널)입니다. [공식] ([Google Threat Intelligence Group, DarkSword iOS 익스플로잇 체인 분석 (2026.3)](https://cloud.google.com/blog/topics/threat-intelligence/darksword-ios-exploit-chain))
- Snapchat 위장 사이트, 튀르키예·말레이시아 미끼 페이지, 침해된 우크라이나 웹사이트에 심은 스크립트(워터링홀)로 기기를 감염시켰습니다. [공식] ([Google Threat Intelligence Group, DarkSword iOS 익스플로잇 체인 분석 (2026.3)](https://cloud.google.com/blog/topics/threat-intelligence/darksword-ios-exploit-chain))
- GHOSTBLADE 등 악성코드는 iMessage·텔레그램·WhatsApp 기록, 키체인, 위치, 사진, 건강 데이터, 암호화폐 지갑 정보를 빼냈습니다. [공식] ([Google Threat Intelligence Group, DarkSword iOS 익스플로잇 체인 분석 (2026.3)](https://cloud.google.com/blog/topics/threat-intelligence/darksword-ios-exploit-chain))
- 애플은 iOS 26.3까지 6개 취약점을 모두 고쳤고 GTIG는 유포 도메인을 세이프 브라우징에 등록했습니다. [공식] ([Google Threat Intelligence Group, DarkSword iOS 익스플로잇 체인 분석 (2026.3)](https://cloud.google.com/blog/topics/threat-intelligence/darksword-ios-exploit-chain))

## 3. 재발 방지 점검 포인트

- **단말 패치:** 업무용 iPhone은 MDM으로 최신 iOS 적용을 강제하고, 고위험 사용자는 잠금 모드(Lockdown Mode)를 켭니다.
- **의심 링크:** 메신저로 받은 공유 링크·미끼 사이트 접속을 DNS 필터로 막습니다.

## 참고 자료

- Google Threat Intelligence Group, DarkSword iOS 익스플로잇 체인 분석 (2026.3.18): https://cloud.google.com/blog/topics/threat-intelligence/darksword-ios-exploit-chain

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
