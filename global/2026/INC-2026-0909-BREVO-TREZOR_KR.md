# [사고 기록] Brevo(메일 발송 SaaS) 경유 Trezor 등 (프랑스)

> 한 줄 요약: 메일 발송 SaaS 계정 120개가 악용돼 하드웨어 지갑 Trezor 공식 주소로 시드 탈취 피싱 발송. 약 2,500명 클릭.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0909-BREVO-TREZOR |
| 대상 | Brevo(메일 발송 SaaS) 경유 Trezor 등 (프랑스) |
| 구분 | 해외 |
| 발생일 | 9.9 |
| 공개일 | 9.9 |
| 유형 | 공급망 |
| 피해 | 발송 계정 120개 악용, Trezor 구독자 34.7만 명에 피싱 |
| 원인 | 메일 발송 SaaS 고객 계정 무단 사용, 방법 미공개 |
| 피해 규모 | 큼 |
| 공격 비용 | 중간 |
| 최초 침투 경로 (공격자 관점) | 협력사·클라우드 경유 |
| 무너진 통제 (실무 관점) | 협력사·클라우드 접근 |
| ATT&CK 초기 침투 | T1199 Trusted Relationship (추정) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- Brevo는 뉴스레터·마케팅 메일 발송 SaaS입니다. 9월 9일 보안 사고로 고객 계정 120개가 무단 사용됐고, 그중 하드웨어 지갑 업체 Trezor 계정으로 구독자 약 34만 7천 명에게 피싱 메일이 나갔습니다 [보도].

## 2. 공격 기법

- 9월 9일 Brevo 사고로 고객 계정 120개가 무단 사용됐고, 공격자는 이 계정들로 메일을 보냈습니다. [보도] ([BleepingComputer, Trezor: 347,000 users targeted in phishing attacks after Brevo breach (2026.9)](https://www.bleepingcomputer.com/news/security/trezor-347-000-users-targeted-in-phishing-attacks-after-brevo-breach/))
- Trezor 계정에선 help@trezor.io 이름으로 'STM32 칩 취약점' 경고를 꾸민 메일이 나갔고, 링크는 앱 설치 뒤 지갑 복구 문구(시드)를 입력하게 했습니다. [공식] ([BleepingComputer, Trezor: 347,000 users targeted in phishing attacks after Brevo breach (2026.9)](https://www.bleepingcomputer.com/news/security/trezor-347-000-users-targeted-in-phishing-attacks-after-brevo-breach/))
- 대상은 구독자 약 34만 7천 명이었고, Trezor가 20분 안에 도메인을 내리기 전까지 약 2,500명이 링크를 눌렀습니다. [공식] ([BleepingComputer, Trezor: 347,000 users targeted in phishing attacks after Brevo breach (2026.9)](https://www.bleepingcomputer.com/news/security/trezor-347-000-users-targeted-in-phishing-attacks-after-brevo-breach/))
- Trezor는 Brevo 계정을 정지했고, Brevo 계정이 어떻게 뚫렸는지(자격증명·API 키 등)는 밝혀지지 않았습니다. [보도] ([BleepingComputer, Trezor: 347,000 users targeted in phishing attacks after Brevo breach (2026.9)](https://www.bleepingcomputer.com/news/security/trezor-347-000-users-targeted-in-phishing-attacks-after-brevo-breach/))

## 3. 재발 방지 점검 포인트

- **발송 SaaS 계정:** 메일 발송 서비스 계정에 MFA·IP 제한을 걸고 API 키 권한을 발송 전용으로 줄입니다.
- **발송 이상 탐지:** 평소와 다른 시간·내용의 대량 발송은 내부 승인을 거치게 합니다.
- **피해 줄이기:** '시드를 묻는 메일은 없다'를 평소 공지하고, 사고 땐 별도 채널로 바로 경고합니다.

## 참고 자료

- BleepingComputer, Trezor: 347,000 users targeted in phishing attacks after Brevo breach (2026.9.11): https://www.bleepingcomputer.com/news/security/trezor-347-000-users-targeted-in-phishing-attacks-after-brevo-breach/
- Privacy Guides, Data Breach Roundup (Sep 4 - 10, 2026) (2026.9.11): https://www.privacyguides.org/news/2026/09/11/data-breach-roundup-sep-4-10-2026/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
