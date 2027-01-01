# [사고 기록] AsyncAPI npm 패키지 (오픈소스, 여러 나라)

> 한 줄 요약: AsyncAPI npm 패키지 5개 버전에 악성코드. CI 워크플로 설정 허점으로 정식 배포 파이프라인이 악성 버전을 올림.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0715-ASYNCAPI-NPM |
| 대상 | AsyncAPI npm 패키지 (오픈소스, 여러 나라) |
| 구분 | 해외 |
| 발생일 | 7.14 |
| 공개일 | 7.15 |
| 유형 | 공급망 |
| 피해 | npm 패키지 5개 버전에 악성코드 심어 배포 |
| 원인 | GitHub Actions pull_request_target 워크플로 악용 |
| 피해 규모 | 큼 |
| 공격 비용 | 낮음 |
| 최초 침투 경로 (공격자 관점) | 웹·API 직접 공략 |
| 무너진 통제 (실무 관점) | 배포 무결성 |
| ATT&CK 초기 침투 | T1190 Exploit Public-Facing Application (추정 매핑) |
| 근거 | [국외(보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- API 명세 도구 AsyncAPI의 npm 패키지 5개 버전(@asyncapi/generator, @asyncapi/specs 등)에 악성 프레임워크 Miasma가 들어간 채 배포됐습니다 [보도].
- 토큰을 훔친 게 아니라 정식 릴리스 워크플로가 악성 버전을 올렸습니다. 그래서 SLSA 출처 증명까지 정상으로 붙었습니다.
- 이 워크플로 허점은 4월에 PoC와 함께 제보됐지만 수정 PR이 머지되지 않은 채 남아 있었습니다.

## 2. 공격 기법

- asyncapi/generator 저장소의 pull_request_target 워크플로가 PR 쪽 코드를 체크아웃해 시크릿 권한으로 실행하는 구조였습니다(이른바 pwn request). [보도] ([The Hacker News, Compromised AsyncAPI npm packages (2026.07)](https://thehackernews.com/2026/07/compromised-asyncapi-npm-packages.html))
- 공격자는 저장소 푸시 권한을 얻어 커밋을 올리고, 정식 릴리스 워크플로가 패키지를 배포하게 했습니다. npm 토큰 탈취나 관리자 계정 탈취는 없었습니다. [보도] ([The Hacker News, Compromised AsyncAPI npm packages (2026.07)](https://thehackernews.com/2026/07/compromised-asyncapi-npm-packages.html))
- 설치 스크립트 없이 require() 시점에 실행되고, IPFS에서 2단계 로더를 받아 Miasma를 띄웁니다. C2 채널은 6가지(HTTP·Nostr·IPFS·이더리움 컨트랙트 등)입니다. [보도] ([The Hacker News, Compromised AsyncAPI npm packages (2026.07)](https://thehackernews.com/2026/07/compromised-asyncapi-npm-packages.html))
- 4월에 이 허점을 PoC(PR #2078)로 제보했지만 수정 PR은 7월 14일까지 머지되지 않았습니다. [보도] ([The Hacker News, Compromised AsyncAPI npm packages (2026.07)](https://thehackernews.com/2026/07/compromised-asyncapi-npm-packages.html))
- 악성 버전 5개는 npm에서 내려갔습니다. 모듈을 불러온 빌드·개발 환경은 침해된 것으로 봐야 합니다. [보도] ([WiseGuru, Weekly Review 2026-07-20 (2026.07)](https://buttondown.com/WiseGuru/archive/weekly-review-2026-07-20/))

## 3. 재발 방지 점검 포인트

- **CI 워크플로:** pull_request_target에서 PR 코드를 체크아웃하는 워크플로를 찾아 없애고, 시크릿 권한을 분리합니다.
- **의존성 반입:** 새 버전은 바로 쓰지 말고 며칠 지연 반입하며, 빌드 서버의 외부 통신(IPFS 등)을 막고 감시합니다.
- **제보 처리:** 외부 보안 제보로 들어온 CI 취약점은 기한을 정해 머지까지 추적합니다.

## 참고 자료

- The Hacker News, AsyncAPI npm 패키지 침해 (2026.7.15): https://thehackernews.com/2026/07/compromised-asyncapi-npm-packages.html
- WiseGuru, Weekly Review 2026-07-20 (2026.7.20): https://buttondown.com/WiseGuru/archive/weekly-review-2026-07-20/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
