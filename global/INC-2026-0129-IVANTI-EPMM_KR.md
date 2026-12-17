# [사고 기록] Ivanti EPMM 제로데이 CVE-2026-1281·1340 (여러 나라)

> 한 줄 요약: 모바일 단말 관리(MDM) 서버 치명 취약점 2건, 실제 악용.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0129-IVANTI-EPMM |
| 대상 | Ivanti EPMM 제로데이 CVE-2026-1281·1340 (여러 나라) |
| 구분 | 해외 |
| 발생일 | - |
| 공개일 | 1.29 |
| 유형 | 대량 악용 취약점 |
| 피해 | 모바일 단말 관리 서버 장악 위험(피해 기관 미공개) |
| 원인 | EPMM 치명 취약점 2건 실제 악용 |
| 피해 규모 | 작음 |
| 공격 비용 | 높음 |
| 최초 침투 경로 (공격자 관점) | 웹·API 직접 공략 |
| 무너진 통제 (실무 관점) | 패치 |
| ATT&CK 초기 침투 | T1190 Exploit Public-Facing Application (추정) |
| 근거 | [국외(보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- Ivanti가 1월 29일 모바일 단말 관리(MDM) 제품 EPMM의 치명 취약점 2건(CVE-2026-1281·CVE-2026-1340)을 공개했고, 실제 악용이 확인됐습니다 [보도].

## 2. 공격 기법

- CERT-EU는 CVE-2026-1281을 포함한 EPMM 치명 취약점 2건이 실제 공격에 쓰였다고 정리했습니다. [보도] ([CERT-EU, Cyber Brief 26-02 (2026년 1월 위협 정리) (2026)](https://cert.europa.eu/publications/threat-intelligence/cb26-02/markdown))
- 피해 기관과 공격 주체는 발표 시점에 공개되지 않았습니다. [보도] ([CERT-EU, Cyber Brief 26-02 (2026년 1월 위협 정리) (2026)](https://cert.europa.eu/publications/threat-intelligence/cb26-02/markdown))
- 찾아본 곳: CERT-EU Cyber Brief 26-02, Ivanti 보안 권고(접속 실패). 취약점 세부 유형과 실제 침투 방식은 이 기록에서 확인하지 못함.

## 3. 재발 방지 점검 포인트

- **MDM 서버 노출:** EPMM 관리·API 포트를 인터넷에 최소로 열고 패치를 바로 적용합니다.
- **침해 흔적 확인:** 패치 전 노출 기간의 웹 로그와 새로 생긴 파일·계정을 점검합니다.

## 참고 자료

- CERT-EU, Cyber Brief 26-02 (2026년 1월 위협 정리) (2026): https://cert.europa.eu/publications/threat-intelligence/cb26-02/markdown

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
