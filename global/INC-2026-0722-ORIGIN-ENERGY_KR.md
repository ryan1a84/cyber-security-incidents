# [사고 기록] 오리진 에너지 (Origin Energy, 호주)

> 한 줄 요약: 호주 에너지 기업 고객 정보 유출. 이름·주소·생년월일·카드 끝자리. 공격자가 공개 협박, 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0722-ORIGIN-ENERGY |
| 대상 | 오리진 에너지 (Origin Energy, 호주) |
| 구분 | 해외 |
| 발생일 | - |
| 공개일 | 7.22 |
| 유형 | 정보 유출 |
| 피해 | 고객 이름·주소·생년월일·카드 끝 4자리 유출 |
| 원인 | 신원 미상 공격자 무단 접근, 경로 미공개 |
| 피해 규모 | 큼 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 호주 에너지 기업 오리진 에너지가 7월 22일 고객 데이터 무단 접근 가능성을 조사 중이라고 밝히고, 다음 날 침해를 확인했습니다 [공식].
- 고객 약 480만 명 가운데 피해 규모는 처음엔 확정하지 못했고, 이후 약 90만 명으로 보도됐습니다 [보도].
- "John Doe"라는 공격자가 언론에 200만 명 데이터를 갖고 있다며 2주 안에 협상하지 않으면 공개하겠다고 협박했습니다 [주장].

## 2. 공격 기법

- 신원 미상 공격자가 일부 고객 데이터에 접근했다고 회사가 확인했습니다. [공식] ([BleepingComputer, Australian energy provider Origin says data breach exposes client data (2026.07)](https://bleepingcomputer.com/news/security/australian-energy-provider-origin-says-data-breach-exposes-client-data))
- 유출 가능 항목은 이름·주소·생년월일·전화번호·계정 정보·카드 끝 4자리·은행 계좌 끝 3자리입니다. 회사는 금융 정보가 불완전해 계정 탈취나 부정 결제엔 쓸 수 없다고 했습니다. [공식] ([BleepingComputer, Australian energy provider Origin says data breach exposes client data (2026.07)](https://bleepingcomputer.com/news/security/australian-energy-provider-origin-says-data-breach-exposes-client-data))
- 피해 고객은 약 90만 명으로 확인됐습니다. [보도] ([BlackFog, The State of Ransomware July 2026 (2026.08)](https://www.blackfog.com/the-state-of-ransomware-july-2026/))
- 공격자는 고객 약 200만 명 데이터를 갖고 있다며 Signal로 협상하라는 협박 사이트를 열었습니다. [주장] ([BleepingComputer, Australian energy provider Origin says data breach exposes client data (2026.07)](https://bleepingcomputer.com/news/security/australian-energy-provider-origin-says-data-breach-exposes-client-data))
- 찾아본 곳: BleepingComputer, BlackFog 7월 정리. 침투 방법·취약점 종류는 미공개.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 고객 DB에 닿는 외부 경로(고객 포털·위탁사 연동·관리자 계정)를 목록으로 만들어 접근 권한을 점검합니다.
- **대량 조회:** 고객 계정 정보 대량 조회·반출을 탐지하는 기준을 둡니다.

## 참고 자료

- BleepingComputer, Australian energy provider Origin says data breach exposes client data (2026.7.23): https://bleepingcomputer.com/news/security/australian-energy-provider-origin-says-data-breach-exposes-client-data
- BlackFog, The State of Ransomware July 2026 (2026.8): https://www.blackfog.com/the-state-of-ransomware-july-2026/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
