# [사고 기록] 크라쿠프시 (mKraków 앱·시청 시스템, 폴란드)

> 한 줄 요약: 시민카드·정기권 앱 기능 중단, 유출 여부 확인 중. 사이버 보안 사고, 원인 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1224-KRAKOW-CITY |
| 대상 | 크라쿠프시 (mKraków 앱·시청 시스템, 폴란드) |
| 구분 | 해외 |
| 발생일 | 12.24 탐지 |
| 공개일 | 12.24 |
| 유형 | 서비스 중단 |
| 피해 | 시민카드·정기권 앱 기능 중단, 유출 여부 확인 중 |
| 원인 | 사이버 보안 사고, 원인 미공개 |
| 피해 규모 | 중간 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [보도] |
| 기록 기준일 | 2026-12-27 |

## 1. 사건 개요

- 크라쿠프시가 12.24 사고를 탐지했습니다. mKraków 앱의 시민카드(Karta Krakowska)·정기권·시간표와 공공데이터 포털이 멈췄습니다. [보도]
- 유효한 정기권도 화면에 보여 줄 수 없게 됐습니다. 개인정보 유출 여부는 확인 중이며 CSIRT NASK에 신고했습니다. [보도]

## 2. 공격 기법

- 침투 방법·취약점 종류는 미공개입니다. [보도] ([Rzeczpospolita, Incydent cyberbezpieczeństwa w Krakowie, nie działają miejskie usługi (2026.12)](https://www.rp.pl/spoleczenstwo/art45682141-incydent-cyberbezpieczenstwa-w-krakowie-nie-dzialaja-miejskie-uslugi))
- 찾아본 곳: Rzeczpospolita.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 경로가 나오기 전까지 외부에 열린 관리 화면과 원격접속을 줄이고, 망 분리 차단 절차를 점검합니다.
- **대체 창구:** 온라인 서비스가 멈췄을 때 쓸 임시 신청·결제 창구와 기한 연장 기준을 미리 정합니다.
- **오프라인 검표:** 앱이 멈춰도 검표원이 유효한 정기권을 확인할 수 있게 카드·종이 확인 수단을 남겨 둡니다.

## 참고 자료

- Rzeczpospolita, Incydent cyberbezpieczeństwa w Krakowie, nie działają miejskie usługi (2026.12.24): https://www.rp.pl/spoleczenstwo/art45682141-incydent-cyberbezpieczenstwa-w-krakowie-nie-dzialaja-miejskie-uslugi

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
