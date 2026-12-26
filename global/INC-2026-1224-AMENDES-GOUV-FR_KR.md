# [사고 기록] Amendes.gouv.fr (교통 과태료 온라인 납부, ANTAI, 프랑스)

> 한 줄 요약: 과태료 온라인 납부 중단, 270만 건 유출은 공격자 주장. 검찰은 ANSSI가 침해를 확인했다고 설명, 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1224-AMENDES-GOUV-FR |
| 대상 | Amendes.gouv.fr (교통 과태료 온라인 납부, ANTAI, 프랑스) |
| 구분 | 해외 |
| 발생일 | 미공개 |
| 공개일 | 12.24 |
| 유형 | 서비스 중단 |
| 피해 | 과태료 온라인 납부 중단, 270만 건 유출은 공격자 주장 |
| 원인 | 검찰은 ANSSI가 침해를 확인했다고 설명, 경로 미공개 |
| 피해 규모 | 큼 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [보도] |
| 기록 기준일 | 2026-12-27 |

## 1. 사건 개요

- 프랑스 내무부는 12월 24일 과태료 온라인 납부를 예방 차원에서 중단했습니다. 전화와 담배 가게 등 다른 납부 방법은 계속됩니다. [보도]
- 파리 검찰은 르몽드에 국가사이버보안청(ANSSI)이 침해를 확인했다고 밝히고 예비 수사를 시작했습니다. 내무부는 ANTAI 시스템에 무단 접근이 있었다는 근거가 없고 현재까지 개인정보 피해도 없다고 했습니다. [보도]
- 공격자는 과태료 자료 270만 건을 공개했다고 주장합니다. [주장]

## 2. 공격 기법

- 내무부는 해당 자료가 외부 결제 업체에 있다고 설명했습니다. 업체 이름은 공개되지 않았습니다. [보도] ([Clubic, 과태료 270만 건 유출 뒤 온라인 납부 중단 (2026.12)](https://www.clubic.com/actualite-645763-le-paiement-en-ligne-des-amendes-est-suspendu-apres-la-fuite-de-2-7-millions-de-pv-et-le-delai-pour-payer-est-plus-court-de-15-jours-par-cheque.html))
- 침투 방법·취약점 종류는 미공개입니다. [보도] ([Clubic, 과태료 270만 건 유출 뒤 온라인 납부 중단 (2026.12)](https://www.clubic.com/actualite-645763-le-paiement-en-ligne-des-amendes-est-suspendu-apres-la-fuite-de-2-7-millions-de-pv-et-le-delai-pour-payer-est-plus-court-de-15-jours-par-cheque.html))
- 찾아본 곳: Clubic(르몽드 인용). 르몽드·franceinfo·ICI 원문은 열지 못함.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 수사 결과가 나올 때까지 기관과 결제 업체가 함께 접속 기록을 보존하고 연동 키를 교체합니다.
- **결제 업체 보관 자료 축소:** 결제 업체에는 납부에 필요한 번호와 금액만 넘기고 납부가 끝나면 지우게 합니다.
- **사칭 문자 경고:** 과태료 납부를 사칭한 문자가 늘 수 있으니 공식 납부 방법만 따로 알립니다.

## 참고 자료

- Clubic, 과태료 270만 건 유출 뒤 온라인 납부 중단 (2026.12.25): https://www.clubic.com/actualite-645763-le-paiement-en-ligne-des-amendes-est-suspendu-apres-la-fuite-de-2-7-millions-de-pv-et-le-delai-pour-payer-est-plus-court-de-15-jours-par-cheque.html

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
