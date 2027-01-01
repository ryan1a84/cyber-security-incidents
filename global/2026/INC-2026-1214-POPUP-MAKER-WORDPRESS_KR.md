# [사고 기록] Popup Maker 워드프레스 플러그인 공지 피드 (여러 나라)

> 한 줄 요약: 구버전 약 30만 사이트 노출, 백도어 플러그인 자동 설치. 공식 공지 피드 변조, 관리자 세션으로 악성 플러그인 설치.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1214-POPUP-MAKER-WORDPRESS |
| 대상 | Popup Maker 워드프레스 플러그인 공지 피드 (여러 나라) |
| 구분 | 해외 |
| 발생일 | 12.13 |
| 공개일 | 12.14 |
| 유형 | 공급망 |
| 피해 | 구버전 약 30만 사이트 노출, 백도어 플러그인 자동 설치 |
| 원인 | 공식 공지 피드 변조, 관리자 세션으로 악성 플러그인 설치 |
| 피해 규모 | 큼 |
| 공격 비용 | 중간 |
| 최초 침투 경로 (공격자 관점) | 협력사·클라우드 경유 |
| 무너진 통제 (실무 관점) | 배포 무결성 |
| ATT&CK 초기 침투 | T1199 Trusted Relationship (추정 매핑) |
| 근거 | [보도] |
| 기록 기준일 | 2026-12-27 |

## 1. 사건 개요

- 설치 수 약 60만의 워드프레스 플러그인 Popup Maker가 관리자 화면에 띄우는 공식 공지 피드에 악성 스크립트가 들어갔습니다. 12월 13일 밤(UTC) 첫 악성 플러그인 설치가 관측됐습니다. [보도]
- 1.17.1부터 1.24.0까지 버전이 대상이며, 절반가량인 약 30만 사이트가 노출됐습니다. 실제 감염된 사이트 수는 공개되지 않았습니다. 1.25.0은 원격 공지 기능을 뺐습니다. [보도]

## 2. 공격 기법

- 관리자가 공지가 뜨는 화면을 열면 스크립트가 관리자 세션으로 WP Uploads Manager라는 가짜 플러그인을 설치했습니다. [보도] ([BleepingComputer, Hackers poison Popup Maker plugin feed to backdoor WordPress websites (2026.12)](https://bleepingcomputer.com/news/security/hackers-poison-popup-maker-plugin-feed-to-backdoor-wordpress-websites))
- 가짜 플러그인은 PHP 실행, 파일 관리, 숨은 관리자 계정 생성 기능을 갖추고 로그인 정보를 공격자에게 보냈습니다. 피드가 뚫린 경위는 공개되지 않았습니다. [보도] ([BleepingComputer, Hackers poison Popup Maker plugin feed to backdoor WordPress websites (2026.12)](https://bleepingcomputer.com/news/security/hackers-poison-popup-maker-plugin-feed-to-backdoor-wordpress-websites))
- 찾아본 곳: BleepingComputer, Wordfence 분석 인용 보도 (Wordfence 원문은 본문을 읽지 못함).

## 3. 재발 방지 점검 포인트

- **관리자 화면 밖에서 업데이트:** 공지가 뜨는 화면을 열지 말고 WP-CLI나 호스팅 관리 도구로 1.25.0 이상으로 올립니다.
- **잔여 백도어 제거:** 업데이트로는 가짜 플러그인이 남으므로 플러그인 목록과 관리자 계정을 대조해 지웁니다.

## 참고 자료

- BleepingComputer, Hackers poison Popup Maker plugin feed to backdoor WordPress websites (2026.12.14): https://bleepingcomputer.com/news/security/hackers-poison-popup-maker-plugin-feed-to-backdoor-wordpress-websites

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
