# [사고 기록] Beget (호스팅, 러시아)

> 한 줄 요약: VPS·S3·쿠버네티스 데이터 삭제, 고객 20만 이상 영향. 관리 시스템 장악 후 와이퍼 실행, 침투 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1109-BEGET-WIPER |
| 대상 | Beget (호스팅, 러시아) |
| 구분 | 해외 |
| 발생일 | 11.1 |
| 공개일 | 11.9 |
| 유형 | 서비스 중단 |
| 피해 | VPS·S3·쿠버네티스 데이터 삭제, 고객 20만 이상 영향 |
| 원인 | 관리 시스템 장악 후 와이퍼 실행, 침투 경로 미공개 |
| 피해 규모 | 큼 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 가용성 (추정) |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 고객 20만 이상의 러시아 호스팅 업체 Beget이 와이퍼 공격으로 인프라 전체를 다시 세우고 있다고 밝혔습니다 [공식].
- VPS 바이너리 백업은 모두 사라졌고 파일 백업도 VPS 고객 절반 정도만 쓸 수 있을 것으로 봤습니다 [보도].

## 2. 공격 기법

- 공격자가 관리 시스템을 장악해 VPS·S3·쿠버네티스 데이터와 CDN·IP 설정을 지웠습니다. [공식] ([BankInfoSecurity, Breach Roundup: eMudhra Revokes Eight More Certs (2026.11)](https://www.bankinfosecurity.com/breach-roundup-emudhra-revokes-eight-more-certs-a-33378))
- 11월 9일 기준 공유 호스팅 60%, 전용 서버 40%를 복구했고 약 1천 대를 수동 점검 중입니다. [공식] ([BankInfoSecurity, Breach Roundup: eMudhra Revokes Eight More Certs (2026.11)](https://www.bankinfosecurity.com/breach-roundup-emudhra-revokes-eight-more-certs-a-33378))
- 데이터 탈취·변조 흔적은 찾지 못했다고 했습니다. [보도] ([BankInfoSecurity, Breach Roundup: eMudhra Revokes Eight More Certs (2026.11)](https://www.bankinfosecurity.com/breach-roundup-emudhra-revokes-eight-more-certs-a-33378))
- 침투 방법·취약점 종류는 미공개.
- 찾아본 곳: BankInfoSecurity 주간 정리, Cyber Management Alliance 11월 정리.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 인프라 관리 시스템 관리자 계정과 외부 접근 경로부터 점검합니다.
- **백업 분리:** 관리 시스템 권한으로 지울 수 없는 오프라인·불변 백업을 따로 둡니다.

## 참고 자료

- BankInfoSecurity, Breach Roundup: eMudhra Revokes Eight More Certs (2026.11.12): https://www.bankinfosecurity.com/breach-roundup-emudhra-revokes-eight-more-certs-a-33378
- Cyber Management Alliance, November 2026: Major Cyber Attacks, Data Breaches, Ransomware Attacks (2026.12): https://www.cm-alliance.com/cybersecurity-blog/cyber-attacks-breaches-ransomware-november-2026

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
