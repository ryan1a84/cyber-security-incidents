# [사고 기록] NHN KCP

> 한 줄 요약: 매출전표 160건, 주문자명·현금영수증 번호(마스킹). 고객용 조회 페이지에서 조건을 바꿔 타인 전표 조회.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1124-NHN-KCP |
| 대상 | NHN KCP |
| 구분 | 국내 |
| 발생일 | 11.17 |
| 공개일 | 11.24 |
| 유형 | 조회 서비스 비정상 조회 |
| 피해 | 매출전표 160건, 주문자명·현금영수증 번호(마스킹) |
| 원인 | 고객용 조회 페이지에서 조건을 바꿔 타인 전표 조회 |
| 피해 규모 | 작음 |
| 공격 비용 | 낮음(추정) |
| 최초 침투 경로 (공격자 관점) | 웹·API 직접 공략 |
| 무너진 통제 (실무 관점) | 인증·인가 (추정) |
| ATT&CK 초기 침투 | T1190 Exploit Public-Facing Application (추정 매핑) |
| 근거 | [공식·보도] |
| 기록 기준일 | 2026-12-15 |

## 1. 사건 개요

- 고객용 조회 페이지에서 조건을 바꿔 타인 전표 조회
- 11.17 오후 외부인이 고객용 조회 페이지에서 매출전표 160건 조회 [보도]
- 주문자명(중간 마스킹)·현금영수증 식별번호(뒤 5자리 마스킹) [공식]
- 금감원·KISA·개인정보위 신고, 조회 대상자 전원 개별 통지 [공식]
- 확인 못 한 점: 금융위 40곳 포함 여부는 업체명 미공개로 모릅니다.

## 2. 공격 기법

- 공격 IP와 함께 '우회 접근 경로'도 차단했다고 밝혔습니다. [공식] ([디지털투데이, NHN KCP·웰컴페이먼츠 등 PG 3사 유출 (2026.11.24)](https://www.digitaltoday.co.kr/en/view/130227/nhn-kcp-welcomepayments-three-pg-firms-data-leak-financial-authorities-urgent-checks))
- 전 서비스에서 같은 유형의 취약점을 점검하고 해당 기능을 비활성화했습니다. [공식] ([디지털투데이, NHN KCP·웰컴페이먼츠 등 PG 3사 유출 (2026.11.24)](https://www.digitaltoday.co.kr/en/view/130227/nhn-kcp-welcomepayments-three-pg-firms-data-leak-financial-authorities-urgent-checks))
- 외부에서 접근 가능한 페이지 전반의 보안을 강화했습니다. [공식] ([디지털투데이, NHN KCP·웰컴페이먼츠 등 PG 3사 유출 (2026.11.24)](https://www.digitaltoday.co.kr/en/view/130227/nhn-kcp-welcomepayments-three-pg-firms-data-leak-financial-authorities-urgent-checks))
- 금융위는 11월 23일 PG사에 가맹점 계정 인증·레거시 시스템 점검을 요구했습니다. [보도] ([전자신문, NHN KCP·KIS정보통신·웰컴페이먼츠도 뚫렸다 (2026.11.24)](https://www.etnews.com/20261124000100))

## 3. 재발 방지 점검 포인트

- **전표 조회 페이지:** 요청자와 조회 전표의 소유 관계를 서버에서 확인합니다. (추정 경로 기준)
- **우회 경로:** 같은 조회 기능의 다른 진입 경로도 같은 검증을 거치게 합니다.
- **전표 조회량:** 한 IP의 타인 전표 연속 조회를 탐지합니다.

## 참고 자료

- 뉴스웨이, 결제 인프라 기업도 뚫렸다…웰컴페이먼츠·NHN KCP·KIS정보통신 (2026.11.24): https://newsway.co.kr/news/view?ud=2026112414133784575
- 전자신문, [단독]NHN KCP·KIS정보통신·웰컴페이먼츠도 뚫렸다 (2026.11.24): https://www.etnews.com/20261124000100
- 디지털투데이, NHN KCP·웰컴페이먼츠 등 PG 3사 유출 (2026.11.24): https://www.digitaltoday.co.kr/en/view/130227/nhn-kcp-welcomepayments-three-pg-firms-data-leak-financial-authorities-urgent-checks

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 2장·3.8·4.5
