# [사고 기록] 바스크 마리나 공기업 EKP (수도·전기 관리망 Tritón, 스페인)

> 한 줄 요약: 오리오·헤타리아 등 마리나 수도·전기 선불 결제 장애, 유출 여부 미확인. 설비 운영 업체 사이버 공격, 방법 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1228-BASQUE-PORTS-EKP |
| 대상 | 바스크 마리나 공기업 EKP (수도·전기 관리망 Tritón, 스페인) |
| 구분 | 해외 |
| 발생일 | 12.21 |
| 공개일 | 12.28 |
| 유형 | 공급망 |
| 피해 | 오리오·헤타리아 등 마리나 수도·전기 선불 결제 장애, 유출 여부 미확인 |
| 원인 | 설비 운영 업체 사이버 공격, 방법 미공개 |
| 피해 규모 | 작음 |
| 공격 비용 | 중간(추정) |
| 최초 침투 경로 (공격자 관점) | 협력사·클라우드 경유 |
| 무너진 통제 (실무 관점) | 협력사·클라우드 접근 |
| ATT&CK 초기 침투 | T1199 Trusted Relationship (추정 매핑) |
| 근거 | [보도] |
| 기록 기준일 | 2026-12-30 |

## 1. 사건 개요

- 12.21: 원격 제어 설비를 운영하는 업체가 공격받았습니다. 12.22 EKP에 알렸습니다. [보도]
- 선불 잔액이 0으로 보였습니다. EKP는 카드 없이 물과 전기를 쓰게 열었습니다. [보도]

## 2. 공격 기법

- 업체를 거친 공격입니다. 업체 이름과 침투 방법은 미공개입니다. [보도] ([DonostiTik, EKP Tritón 망 장애 원인은 사이버 공격 (2026.12.28)](https://www.donostitik.com/ekp-confirma-que-un-ciberataque-provoco-la-caida-de-la-red-triton-en-los-puertos-deportivos-vascos/))
- 찾아본 곳: DonostiTik, Datos Filtrados.

## 3. 재발 방지 점검 포인트

- **원격 설비:** 업체 서버가 멈춰도 현장에서 물·전기를 쓸 수 있는 수동 방식을 둡니다.

## 참고 자료

- DonostiTik, EKP Tritón 망 장애 원인은 사이버 공격 (2026.12.28): https://www.donostitik.com/ekp-confirma-que-un-ciberataque-provoco-la-caida-de-la-red-triton-en-los-puertos-deportivos-vascos/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
