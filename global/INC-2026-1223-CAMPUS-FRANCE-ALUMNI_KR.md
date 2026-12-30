# [사고 기록] 캠퍼스 프랑스 (France Alumni 플랫폼, 기술 업체 경유, 프랑스)

> 한 줄 요약: 회원 이름·생년월일·연락처·비밀번호 해시, 인원 미공개(전체 회원 약 68만 7천 명). 기술 협력 업체 시스템 침해.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1223-CAMPUS-FRANCE-ALUMNI |
| 대상 | 캠퍼스 프랑스 (France Alumni 플랫폼, 기술 업체 경유, 프랑스) |
| 구분 | 해외 |
| 발생일 | 12.17 |
| 공개일 | 12.23 |
| 유형 | 공급망 |
| 피해 | 회원 이름·생년월일·연락처·비밀번호 해시, 인원 미공개(전체 회원 약 68만 7천 명) |
| 원인 | 기술 협력 업체 시스템 침해 |
| 피해 규모 | 큼 |
| 공격 비용 | 중간 |
| 최초 침투 경로 (공격자 관점) | 협력사·클라우드 경유 |
| 무너진 통제 (실무 관점) | 협력사·클라우드 접근 |
| ATT&CK 초기 침투 | T1199 Trusted Relationship (추정 매핑) |
| 근거 | [공식·보도] |
| 기록 기준일 | 2026-12-30 |

## 1. 사건 개요

- 12.17~12.20: 플랫폼에서 개인정보가 빠져나갔습니다. 12.19 플랫폼을 내렸습니다. [공식]
- 12.23 CNIL에 신고했고 12.28 복구하며 공개했습니다. [공식]
- 은행 정보는 확인되지 않았습니다. 많은 회원은 이름과 생년월일만 해당합니다. [공식]

## 2. 공격 기법

- 공격은 기술 협력 업체 시스템을 거쳤습니다. 업체 이름과 취약점 종류는 미공개입니다. [공식] ([캠퍼스 프랑스, France Alumni 보안 사고 안내 (2026.12.28)](https://www.campusfrance.org/fr/incident-de-securite-france-alumni-information-sur-vos-donnees-personnelles))
- 찾아본 곳: 캠퍼스 프랑스 공지, FrenchBreaches.

## 3. 재발 방지 점검 포인트

- **협력 업체:** 업체 계정은 작업할 때만 열고 회원 DB 직접 접근을 막습니다.
- **회원:** 같은 비밀번호를 쓴 다른 서비스도 바꿉니다.

## 참고 자료

- 캠퍼스 프랑스, France Alumni 보안 사고 안내 (2026.12.28): https://www.campusfrance.org/fr/incident-de-securite-france-alumni-information-sur-vos-donnees-personnelles
- FrenchBreaches, France Alumni 회원 정보 유출 (2026.12.28): https://frenchbreaches.com/alertes/campus-france-alumni-cyberattaque-fuite-donnees-my7oghi2xfkkncps79

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
