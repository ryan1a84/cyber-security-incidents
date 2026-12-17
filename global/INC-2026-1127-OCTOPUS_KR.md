# [사고 기록] Octopus (교통카드·결제, 홍콩)

> 한 줄 요약: FPS 수취인 기록 약 60만 건, 신분증 사본 약 700건. FPS 송금 연결 구간 무단 접근, 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1127-OCTOPUS |
| 대상 | Octopus (교통카드·결제, 홍콩) |
| 구분 | 해외 |
| 발생일 | 11.27 |
| 공개일 | 11.27 |
| 유형 | 정보 유출 |
| 피해 | FPS 수취인 기록 약 60만 건, 신분증 사본 약 700건 |
| 원인 | FPS 송금 연결 구간 무단 접근, 경로 미공개 |
| 피해 규모 | 큼 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 11월 27일(금) 시스템 공격을 처음 알리며 고객 약 7,500명·가맹점 약 2.2만 곳 정보가 걸렸다고 했습니다 [보도].
- 12월 2일 2차 발표에서 FPS(홍콩 실시간 송금) 수취인 기록 약 60만 건(이름·은행명·휴대전화번호)과 실명 카드 신청 때 받은 신분증 사본 약 700건으로 범위를 넓혔습니다 [공식].
- 계좌번호·카드·로그인 정보·비밀번호는 없고 자금 이동이나 금전 피해도 확인되지 않았다고 했습니다 [공식].

## 2. 공격 기법

- 침해는 Octopus와 FPS를 잇는 연결 구간에서 일어났고, 휴대전화번호로 은행에 보내는 송금이 한때 영향을 받았습니다. [보도] ([China Daily HK, Octopus FPS 수취인 기록 유출 후속 보도 (2026.12.3)](https://www.chinadailyhk.com/article/643672))
- 침투 방법·취약점 종류는 미공개입니다. 회사는 "권한 없는 제3자"라고만 밝혔습니다. [공식] ([The Standard, Octopus cyberattack exposes 600,000 FPS payee records, 700 ID copies (2026.12.2)](https://www.thestandard.com.hk/finance/article/350283/Octopus-cyberattack-exposes-600000-FPS-payee-records-700-ID-copies))
- 외부 보안업체 두 곳에 조사를 맡기고 개인정보보호공서(PCPD) 등에 신고했습니다. [공식] ([The Standard, Octopus cyberattack exposes 600,000 FPS payee records, 700 ID copies (2026.12.2)](https://www.thestandard.com.hk/finance/article/350283/Octopus-cyberattack-exposes-600000-FPS-payee-records-700-ID-copies))
- 찾아본 곳: The Standard, China Daily HK 보도.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 송금 연동 구간의 API 인증과 수취인 조회 권한부터 점검합니다.
- **신분증 사본:** 실명 카드 신청 때 받은 신분증 사본의 보관 기간과 분리 저장을 점검합니다.

## 참고 자료

- The Standard, Octopus cyberattack exposes 600,000 FPS payee records, 700 ID copies (2026.12.2): https://www.thestandard.com.hk/finance/article/350283/Octopus-cyberattack-exposes-600000-FPS-payee-records-700-ID-copies
- China Daily HK, Octopus FPS 수취인 기록 유출 후속 보도 (2026.12.3): https://www.chinadailyhk.com/article/643672

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
