# [사고 기록] 경찰 법률 데이터베이스 PNLD (영국)

> 한 줄 요약: 잉글랜드·웨일스 경찰이 쓰는 법률 DB에서 연락처 유출. 공격자는 13.5만 건이라 주장.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0803-UK-PNLD |
| 대상 | 경찰 법률 데이터베이스 PNLD (영국) |
| 구분 | 해외 |
| 발생일 | 7.26 |
| 공개일 | 8.3 |
| 유형 | 정보 유출 |
| 피해 | 경찰·사법 종사자 이름·소속·이메일 유출, 약 13.5만 건(주장) |
| 원인 | ExfilSquad 침투 후 유출·협박, 경로 미공개 |
| 피해 규모 | 중간 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- PNLD는 잉글랜드·웨일스 43개 경찰과 영국 교통경찰이 30년 넘게 쓰는 법률 정보 서비스이고, 대국민 질의 사이트 Ask the Police도 운영합니다 [보도].
- PNLD는 침해와 연락처 공개를 확인했고 국가범죄청(NCA)과 조사 중이며 ICO에 신고했습니다 [공식].
- 비밀번호·인증정보와 피해자·증인·피의자 정보는 영향이 없다고 했습니다 [공식].

## 2. 공격 기법

- 7월 26일(일) 침입을 탐지했습니다. [공식] ([BleepingComputer, ExfilSquad의 영국 경찰 10만여 명 정보 유출 (2026.8)](https://www.bleepingcomputer.com/news/security/exfilsquad-hackers-leak-info-of-over-100-000-uk-police-officers-staff/))
- 유출 항목은 경찰관·직원·형사사법 종사자·정부 협력자의 이름·소속·이메일, Ask the Police 질문자 이름·이메일입니다. [공식] ([BleepingComputer, ExfilSquad의 영국 경찰 10만여 명 정보 유출 (2026.8)](https://www.bleepingcomputer.com/news/security/exfilsquad-hackers-leak-info-of-over-100-000-uk-police-officers-staff/))
- ExfilSquad는 약 13.5만 건(구독자 11.4만, 질문자 2.1만)·1.9GB를 가져갔다며 표본을 공개하고 몸값을 요구했습니다. [주장] ([BleepingComputer, ExfilSquad의 영국 경찰 10만여 명 정보 유출 (2026.8)](https://www.bleepingcomputer.com/news/security/exfilsquad-hackers-leak-info-of-over-100-000-uk-police-officers-staff/))
- 침투 방법·취약점 종류는 미공개.
- 찾아본 곳: BleepingComputer(PNLD 입장 인용), Privacy Guides·cm-alliance 8월 정리.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 기관 구독형 서비스는 구독자 DB에 닿는 웹·관리 경로와 관리자 계정을 먼저 점검합니다.
- **피해 줄이기:** 수사기관 종사자 연락처가 나간 만큼 표적 피싱 경보를 곧바로 내립니다.

## 참고 자료

- BleepingComputer, ExfilSquad hackers leak info of over 100,000 UK police officers, staff (2026.8.3): https://www.bleepingcomputer.com/news/security/exfilsquad-hackers-leak-info-of-over-100-000-uk-police-officers-staff/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
