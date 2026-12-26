# [사고 기록] Yazio (칼로리·식단 기록 앱, 독일)

> 한 줄 요약: 최소 2,650만 명 이름·이메일·생년월일·체중·식단 목표. 내부 데이터 분석 환경 무단 접근, 자격증명·키 유출.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1202-YAZIO |
| 대상 | Yazio (칼로리·식단 기록 앱, 독일) |
| 구분 | 해외 |
| 발생일 | 11.15 |
| 공개일 | 12.02 |
| 유형 | 정보 유출 |
| 피해 | 최소 2,650만 명 이름·이메일·생년월일·체중·식단 목표 |
| 원인 | 내부 데이터 분석 환경 무단 접근, 자격증명·키 유출 |
| 피해 규모 | 큼 |
| 공격 비용 | 중간(추정) |
| 최초 침투 경로 (공격자 관점) | 계정·키 사용 (추정) |
| 무너진 통제 (실무 관점) | 계정·키·세션 (추정) |
| ATT&CK 초기 침투 | T1078 Valid Accounts (추정 매핑) |
| 근거 | [보도] |
| 기록 기준일 | 2026-12-27 |

## 1. 사건 개요

- Yazio가 12.2 고객센터 공지로 11.15 침해를 공개했습니다. 침해는 사흘 뒤 발견했습니다. [보도]
- 12.21 보도에서 피해가 최소 2,650만 명으로 알려졌습니다. 이름, 이메일, 생년월일, 키·체중, 식단 목표, 구독·청구 정보, 도시·우편번호와 Polar 등 연동 서비스 데이터가 대상입니다. [보도]
- 회사는 비밀번호, 전체 카드번호, 계좌번호는 유출되지 않았고 악용 흔적도 없다고 밝혔습니다. 캘리포니아·텍사스주에도 통지문을 냈습니다. [보도]

## 2. 공격 기법

- 공격자는 내부 데이터 분석 환경에 접근했습니다. [보도] ([BleepingComputer, Yazio data breach exposes personal data of 26.5 million users (2026.12)](https://bleepingcomputer.com/news/security/yazio-data-breach-exposes-personal-data-of-265-million-users))
- 회사는 유출된 자격증명과 키를 교체하고 Polar 연동 토큰을 폐기했습니다. [보도] ([BleepingComputer, Yazio data breach exposes personal data of 26.5 million users (2026.12)](https://bleepingcomputer.com/news/security/yazio-data-breach-exposes-personal-data-of-265-million-users))
- 자격증명·키를 교체한 점으로 보아 탈취한 키나 계정이 쓰였을 가능성이 있습니다. [추정] ([BleepingComputer, Yazio data breach exposes personal data of 26.5 million users (2026.12)](https://bleepingcomputer.com/news/security/yazio-data-breach-exposes-personal-data-of-265-million-users))
- 침투 방법·취약점 종류는 미공개입니다. [보도] ([BleepingComputer, Yazio data breach exposes personal data of 26.5 million users (2026.12)](https://bleepingcomputer.com/news/security/yazio-data-breach-exposes-personal-data-of-265-million-users))
- 찾아본 곳: BleepingComputer(회사 공지·통지문 인용), 회사 공지 원문은 열지 못함.

## 3. 재발 방지 점검 포인트

- **분석 환경 최소화:** 분석용 저장소에는 이름·이메일을 빼고 가명 처리한 값만 넣습니다. (추정 경로 기준)
- **키 수명 단축:** 분석 환경 키와 외부 연동 토큰은 짧게 쓰고 자동 교체하며, 접속 IP를 제한합니다. (추정 경로 기준)
- **대량 조회 탐지:** 분석 저장소에서 평소보다 큰 조회·내려받기가 생기면 바로 경보가 울리게 합니다.

## 참고 자료

- BleepingComputer, Yazio data breach exposes personal data of 26.5 million users (2026.12.21): https://bleepingcomputer.com/news/security/yazio-data-breach-exposes-personal-data-of-265-million-users

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
