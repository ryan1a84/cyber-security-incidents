# [사고 기록] Zeabur (개발자 호스팅 플랫폼, 대만 추정)

> 한 줄 요약: 두 달 새 두 번째 침해로 32만 계정·환경변수 320만 건 노출, 결국 서비스 종료. 만료 없는 관리자 토큰이 화근.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1020-ZEABUR |
| 대상 | Zeabur (개발자 호스팅 플랫폼, 대만 추정) |
| 구분 | 해외 |
| 발생일 | 10.14 |
| 공개일 | 10.20 |
| 유형 | 정보 유출 |
| 피해 | 32만 계정·환경변수 320만 건 노출, 서비스 종료 결정 |
| 원인 | 8월 침해 때 샌 평문 관리자 자격증명·클라우드 키 재사용 |
| 피해 규모 | 큼 |
| 공격 비용 | 낮음 |
| 최초 침투 경로 (공격자 관점) | 계정·키 사용 |
| 무너진 통제 (실무 관점) | 계정·키·세션 |
| ATT&CK 초기 침투 | T1078 Valid Accounts (추정 매핑) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 배포·호스팅 플랫폼 Zeabur가 10월 14~15일 두 번째 침해를 공개하고 서비스 종료를 발표했습니다 [공식].
- 9개 리전 공유 클러스터의 321,810개 계정과 환경변수 320만 건 이상이 노출됐습니다 [공식].
- 12월 1일 갱신을 막고 12월 31일까지 서버를 모두 내립니다 [공식].

## 2. 공격 기법

- 8월 첫 침해는 고객의 NextChat 앱 취약점에서 시작해 격리가 약한 내부망을 거쳐 AWS 자격증명과 운영 DB까지 갔습니다. [보도] ([BleepingComputer, Zeabur shutting down after second security breach in two months (2026.10.20)](https://www.bleepingcomputer.com/news/security/zeabur-shutting-down-after-second-security-breach-in-two-months/))
- 10월에는 유출된 관리자 자격증명·클라우드 키로 공유 호스팅 클러스터·전용 서버·내부 시스템·운영 DB를 차례로 장악했습니다. [공식] ([BleepingComputer, Zeabur shutting down after second security breach in two months (2026.10.20)](https://www.bleepingcomputer.com/news/security/zeabur-shutting-down-after-second-security-breach-in-two-months/))
- 관리자 토큰은 만료 기한 없이 2024년 1월 이후 교체되지 않았고, 관리 포털이 외부에 열려 있었습니다. 자격증명도 암호화하지 않았습니다. [공식] ([BleepingComputer, Zeabur shutting down after second security breach in two months (2026.10.20)](https://www.bleepingcomputer.com/news/security/zeabur-shutting-down-after-second-security-breach-in-two-months/))
- GCP 서버 101대에 root 로그인, 50대에 SSH 키 추가, 고객 디스크 사본 16개를 공격자 VM에 붙인 흔적이 나왔습니다. [공식] ([BleepingComputer, Zeabur shutting down after second security breach in two months (2026.10.20)](https://www.bleepingcomputer.com/news/security/zeabur-shutting-down-after-second-security-breach-in-two-months/))

## 3. 재발 방지 점검 포인트

- **침해 후 키 교체:** 첫 침해 뒤 모든 관리자 토큰·클라우드 키를 폐기·재발급하고 만료 기한을 둡니다.
- **관리 포털:** 관리 포털을 외부에서 떼고 관리자 접속에 MFA를 겁니다.
- **고객 격리:** 고객 앱과 내부 관리망을 분리해 한 고객 앱 취약점이 플랫폼 전체로 번지지 않게 합니다.

## 참고 자료

- BleepingComputer, Zeabur shutting down after second security breach in two months (2026.10.20): https://www.bleepingcomputer.com/news/security/zeabur-shutting-down-after-second-security-breach-in-two-months/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
