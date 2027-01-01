# [사고 기록] AkzoNobel 미국 사업장 (네덜란드)

> 한 줄 요약: 도료 업체 미국 사업장 1곳 침해, Anubis 랜섬웨어 조직이 자료 공개. 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0303-AKZONOBEL |
| 대상 | AkzoNobel 미국 사업장 (네덜란드) |
| 구분 | 해외 |
| 발생일 | - |
| 공개일 | 3.3 |
| 유형 | 랜섬웨어 |
| 피해 | 미국 사업장 1곳 침해, Anubis가 170GB 탈취 주장 |
| 원인 | 랜섬웨어 침해, 경로 미공개 |
| 피해 규모 | 작음 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 네덜란드 도료 대기업 AkzoNobel이 3월 3일 미국 사업장 1곳의 사이버 공격을 확인했습니다 [공식].
- 회사는 사고가 해당 사업장에 한정됐고 이미 차단했다고 밝혔습니다 [공식]. Anubis 랜섬웨어 조직이 약 170GB 탈취를 주장했습니다 [주장].

## 2. 공격 기법

- 회사는 침해가 사업장 한 곳에 국한됐고 영향받은 쪽에 통지하겠다고 했습니다. [공식] ([BleepingComputer, Paint maker giant AkzoNobel confirms cyberattack on US site (2026.3)](https://www.bleepingcomputer.com/news/security/paint-maker-giant-akzonobel-confirms-cyberattack-on-us-site/))
- Anubis는 고객 계약서·여권 스캔·기술 사양서 등 약 17만 개 파일을 가져갔다고 주장하며 일부를 공개했습니다. [주장] ([BleepingComputer, Paint maker giant AkzoNobel confirms cyberattack on US site (2026.3)](https://www.bleepingcomputer.com/news/security/paint-maker-giant-akzonobel-confirms-cyberattack-on-us-site/))
- 침투 방법·취약점 종류는 미공개.
- 찾아본 곳: BleepingComputer 보도, Check Point 3월 9일 주간 위협 보고서.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 사업장 단위 네트워크에서 외부 원격 접속(VPN·RDP)과 관리자 계정부터 점검합니다.
- **사업장 분리:** 한 사업장 침해가 본사·다른 공장으로 번지지 않게 망을 나눕니다.

## 참고 자료

- BleepingComputer, Paint maker giant AkzoNobel confirms cyberattack on US site (2026.3.3): https://www.bleepingcomputer.com/news/security/paint-maker-giant-akzonobel-confirms-cyberattack-on-us-site/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
