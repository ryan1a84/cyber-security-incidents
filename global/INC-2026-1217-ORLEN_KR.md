# [사고 기록] Orlen (정유·에너지, 폴란드)

> 한 줄 요약: 주유소 카드 결제·유류 출하 차질, 가스 거래 중단. 인프라 일부 랜섬웨어 공격, 침투 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1217-ORLEN |
| 대상 | Orlen (정유·에너지, 폴란드) |
| 구분 | 해외 |
| 발생일 | 12.17 |
| 공개일 | 12.17 |
| 유형 | 랜섬웨어 |
| 피해 | 주유소 카드 결제·유류 출하 차질, 가스 거래 중단 |
| 원인 | 인프라 일부 랜섬웨어 공격, 침투 경로 미공개 |
| 피해 규모 | 큼 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [보도] |
| 기록 기준일 | 2026-12-27 |

## 1. 사건 개요

- 12.17 폴란드 최대 정유사 Orlen이 랜섬웨어 공격을 받아 일부 주유소가 현금만 받았고, 리투아니아 주유소와 체코 도매 사업까지 영향을 받았습니다. [보도]
- 폴란드 전력거래소의 가스 거래를 멈췄고, 푸옥 정유공장은 IT 시스템에서 분리해 독립 운전했습니다. [보도]
- 12.18 모든 저유소 운영을 복구했습니다. 배후는 확정되지 않았고 대변인은 "동쪽에서 온 공격일 가능성"을 언급했습니다. [보도]

## 2. 공격 기법

- 랜섬웨어가 인프라 일부에 쓰였고, 회사는 확산을 막으려고 정유공장을 IT 시스템에서 분리했습니다. [보도] ([Dark Reading, Hackers Hit 2 Polish Energy Companies, Cause Disruption (2026.12)](https://www.darkreading.com/cyberattacks-data-breaches/hackers-hit-2-polish-energy-companies-disruption))
- 침투 방법·취약점 종류는 미공개입니다. [보도] ([Dark Reading, Hackers Hit 2 Polish Energy Companies, Cause Disruption (2026.12)](https://www.darkreading.com/cyberattacks-data-breaches/hackers-hit-2-polish-energy-companies-disruption))
- 찾아본 곳: Dark Reading, Security Affairs.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 경로가 나오기 전까지 외부에 열린 관리 화면과 원격접속을 줄이고, 망 분리 차단 절차를 점검합니다.
- **업무망·운영망 분리:** 결제·물류·생산 시스템을 사무 IT와 나눠, 사무 시스템을 꺼도 핵심 업무가 돌아가게 합니다.
- **오프라인 백업:** 복구 시험을 마친 오프라인 백업과 수작업 전환 절차를 갖춰 암호화 공격에도 업무를 이어 갑니다.

## 참고 자료

- Dark Reading, Hackers Hit 2 Polish Energy Companies, Cause Disruption (2026.12.18): https://www.darkreading.com/cyberattacks-data-breaches/hackers-hit-2-polish-energy-companies-disruption
- Security Affairs, Poland's Energy Sector Faces Another Cyberattack, One Year After DynoWiper (2026.12.17): https://securityaffairs.com/205799/security/polands-energy-sector-faces-another-cyberattack-one-year-after-dynowiper.html

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
