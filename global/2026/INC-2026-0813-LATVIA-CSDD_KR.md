# [사고 기록] 라트비아 도로교통안전국 CSDD (라트비아)

> 한 줄 요약: 약 120만 명 개인식별번호·차량·납부 기록 유출. 기관 시스템 침해, 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0813-LATVIA-CSDD |
| 대상 | 라트비아 도로교통안전국 CSDD (라트비아) |
| 구분 | 해외 |
| 발생일 | 8.8~8.9 |
| 공개일 | 8.13 |
| 유형 | 정보 유출 |
| 피해 | 약 120만 명 개인식별번호·차량·납부 기록 유출 |
| 원인 | 기관 시스템 침해, 경로 미공개 |
| 피해 규모 | 큼 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 라트비아 도로교통안전국(CSDD)이 8월 13일 공격을 공개했습니다 [공식]. 인구 3분의 2 수준인 약 120만 명 정보가 빠져나갔고, 대통령 발언 뒤 경영진·감독위원회가 모두 사임했습니다 [보도].

## 2. 공격 기법

- 공격은 8월 8~9일에 있었고, 개인식별번호·이름·일부 주소·번호판·차량 정보·과거 납부 기록이 유출됐습니다. [보도] ([Cybernews, Huge Latvia data breach exposes 1.2M citizens' data (2026.08)](https://cybernews.com/security/latvia-csdd-cyberattack-personal-data-stolen/))
- 기관은 개인정보 감독기관과 CERT.LV에 72시간 안에 신고하지 않았습니다. [보도] ([Cybernews, Huge Latvia data breach exposes 1.2M citizens' data (2026.08)](https://cybernews.com/security/latvia-csdd-cyberattack-personal-data-stolen/))
- 침투 방법·취약점 종류는 미공개.
- 찾아본 곳: Cybernews 보도.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 납부·차량 조회용 외부 웹서비스와 관리자 계정부터 점검합니다.
- **신고 체계:** 탐지 뒤 72시간 신고·공지 절차를 책임자와 함께 문서로 정해 둡니다.

## 참고 자료

- Cybernews, Huge Latvia data breach exposes 1.2M citizens' data (2026.08.28): https://cybernews.com/security/latvia-csdd-cyberattack-personal-data-stolen/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
