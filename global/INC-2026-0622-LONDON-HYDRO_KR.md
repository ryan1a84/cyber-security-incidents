# [사고 기록] 런던 하이드로 (London Hydro, 캐나다)

> 한 줄 요약: 전력 고객 연락처·계정·계량기 정보 유출 가능성. 규모·경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0622-LONDON-HYDRO |
| 대상 | 런던 하이드로 (London Hydro, 캐나다) |
| 구분 | 해외 |
| 발생일 |  |
| 공개일 | 6.22 |
| 유형 | 정보 유출 |
| 피해 | 고객 연락처·요금 계정·계량기 정보 유출 가능성 |
| 원인 | 불법 접근, 경로 미공개 |
| 피해 규모 | 작음 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 고객 16만 명 넘는 캐나다 온타리오주 런던시 전력회사가 고객 개인정보 일부가 노출됐을 수 있다며 통지를 시작했습니다 [공식].
- 피해 고객 수와 실제 반출 여부, 전력망 운영 시스템 영향은 밝히지 않았습니다 [보도].

## 2. 공격 기법

- 노출 가능 항목은 이름·주소·이메일·전화번호, 계정·청구 번호, 공급 주소, 요금제·계약 시작일, 계량기 정보입니다. [공식] ([SC Media, London Hydro customer data potentially compromised in security incident (2026.6)](https://www.scworld.com/brief/london-hydro-customer-data-potentially-compromised-in-security-incident))
- 은행·카드 정보, 생년월일, 정부 발급 신분증 번호는 빠졌다고 했습니다. [공식] ([SC Media, London Hydro customer data potentially compromised in security incident (2026.6)](https://www.scworld.com/brief/london-hydro-customer-data-potentially-compromised-in-security-incident))
- 침투 방법·취약점 종류는 미공개.
- 찾아본 곳: SC Media(The Register 보도 인용), cm-alliance 6월 정리.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 고객 정보 시스템(CIS)과 청구 시스템에 닿는 외부 경로·위탁 계정부터 점검합니다.
- **2차 피해:** 계정·계량기 번호가 섞인 정보는 요금 사칭 피싱에 바로 쓰입니다. 고객 공지에 회사가 쓰는 연락 채널을 못박아 둡니다.

## 참고 자료

- SC Media, London Hydro customer data potentially compromised in security incident (2026.6.22): https://www.scworld.com/brief/london-hydro-customer-data-potentially-compromised-in-security-incident

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
