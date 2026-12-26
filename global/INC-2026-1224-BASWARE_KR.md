# [사고 기록] Basware (전자 세금계산서·매입 자동화, 핀란드)

> 한 줄 요약: 고객사 공급업체 정보·송장·계정 접근, 서비스 차질. 전자 송장 플랫폼 무단 접근, 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1224-BASWARE |
| 대상 | Basware (전자 세금계산서·매입 자동화, 핀란드) |
| 구분 | 해외 |
| 발생일 | 12.15~18 |
| 공개일 | 12.24 |
| 유형 | 공급망 |
| 피해 | 고객사 공급업체 정보·송장·계정 접근, 서비스 차질 |
| 원인 | 전자 송장 플랫폼 무단 접근, 경로 미공개 |
| 피해 규모 | 큼 |
| 공격 비용 | 중간(추정) |
| 최초 침투 경로 (공격자 관점) | 협력사·클라우드 경유 |
| 무너진 통제 (실무 관점) | 협력사·클라우드 접근 |
| ATT&CK 초기 침투 | T1199 Trusted Relationship (추정 매핑) |
| 근거 | [보도] |
| 기록 기준일 | 2026-12-27 |

## 1. 사건 개요

- 전자 송장 업체 Basware 플랫폼에 외부인이 접근했습니다. 공격 시점은 12.15(Belga)와 12.18(BornCity)로 보도가 엇갈립니다. [보도]
- 공급업체 정보·송장·이용자 계정이 대상입니다. 고객사는 ENGIE·Carglass France·DHL 등 전 세계 6,500곳이 넘습니다. [보도]
- 벨기에 Europabank는 과거 송장을 받은 고객 약 2만 명의 기록이 열람됐을 수 있다며 연동을 끊었습니다. [보도]

## 2. 공격 기법

- 침투 방법·취약점 종류는 미공개입니다. [보도] ([BornCity, Sicherheits-News Sammelbeitrag (2026.12)](https://borncity.com/blog/2026/12/24/sicherheits-news-sammelbeitrag-zum-24-12-2026/))
- 찾아본 곳: BornCity, DH(Belga).

## 3. 재발 방지 점검 포인트

- **연동 즉시 차단:** 협력사 침해가 알려지면 API 키·연동 계정을 바로 끊고 재발급하는 절차와 담당자를 정해 둡니다.
- **송장 계좌 대조:** 재개 뒤 받은 송장은 계좌번호와 금액을 기존 거래처 정보와 대조한 다음 지급합니다.
- **SaaS 고객 격리:** 한 고객사나 공용 도구가 뚫려도 다른 고객사 자료로 넘어가지 못하게 테넌트별 키와 저장소를 나눕니다.

## 참고 자료

- BornCity, Sicherheits-News Sammelbeitrag (2026.12.24): https://borncity.com/blog/2026/12/24/sicherheits-news-sammelbeitrag-zum-24-12-2026/
- DH(Belga), Un incident de sécurité chez le partenaire de facturation d'Europabank (2026.12.24): https://www.dhnet.be/dernieres-depeches/2026/12/24/cyberattaques-un-incident-de-securite-chez-le-partenaire-de-facturation-deuropabank-BF3LKLIPORERXKNKQWOH4KMJ5M/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
