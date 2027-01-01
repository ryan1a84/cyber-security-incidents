# [사고 기록] Bittensor (분산형 AI 네트워크, TAO, 여러 나라)

> 한 줄 요약: 계정 5개에서 약 22만 9천 TAO 이동(약 3,700만 달러), 체인 일시 정지. 지갑 이전 기능의 RISC Zero 증명 검증 결함, 12.15 패치 미적용.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1230-BITTENSOR |
| 대상 | Bittensor (분산형 AI 네트워크, TAO, 여러 나라) |
| 구분 | 해외 |
| 발생일 | 12.30 |
| 공개일 | 12.30 |
| 유형 | 가상자산 탈취 |
| 피해 | 계정 5개에서 약 22만 9천 TAO 이동(약 3,700만 달러), 체인 일시 정지 |
| 원인 | 지갑 이전 기능의 RISC Zero 증명 검증 결함, 12.15 패치 미적용 |
| 피해 규모 | 큼 |
| 공격 비용 | 낮음(추정) |
| 최초 침투 경로 (공격자 관점) | 웹·API 직접 공략 |
| 무너진 통제 (실무 관점) | 패치 |
| ATT&CK 초기 침투 | T1190 Exploit Public-Facing Application (추정 매핑) |
| 근거 | [보도] |
| 기록 기준일 | 2027-01-01 |

## 1. 사건 개요

- 12.10: 양자내성 키로 지갑을 옮기는 기능을 넣었습니다. [보도]
- 12.30: 공격자가 계정 6개에 자기 키를 묶고 5개에서 자산을 뺐습니다. 15만 9천 TAO는 브리지로 체인 밖으로 나갔습니다. [보도]
- 12.30 06:22(UTC): 체인을 멈췄고 17:32에 다시 열었습니다. 약 9만 1천 TAO를 되찾았습니다. [보도]
- 체이널리시스는 자금 흐름이 12.21 SynFutures 공격과 이어진다고 했습니다. [보도]

## 2. 공격 기법

- RISC Zero 3.1.0 이하는 거짓 내용의 증명도 통과시킬 수 있었습니다. 공급사는 12.15 3.2.0으로 고쳤습니다. CVE 번호는 없고 권고 번호는 GHSA-2hwm-f3w3-mqh4입니다. [공식] ([RISC Zero, GHSA-2hwm-f3w3-mqh4 (2026.12.15)](https://github.com/risc0/risc0/security/advisories/GHSA-2hwm-f3w3-mqh4))
- Bittensor는 이 코드를 복사해 고쳐 쓰고 있어 업데이트를 놓쳤습니다. [보도] ([crypto.news, Bittensor hack exposes missed patch (2026.12.31)](https://crypto.news/bittensor-hack-risc-zero-missed-security-patch/))
- 위조된 소유 증명으로 기존 계정에 공격자 키를 연결했습니다. [보도] ([crypto.news, Bittensor hack exposes missed patch (2026.12.31)](https://crypto.news/bittensor-hack-risc-zero-missed-security-patch/))
- 찾아본 곳: crypto.news, Cryptonomist, RISC Zero 권고, GitHub 온체인 검증 자료.

## 3. 재발 방지 점검 포인트

- **복사한 코드:** 외부 라이브러리를 저장소에 복사해 쓰면 원본 보안 권고를 따로 구독하고 담당자를 둡니다.
- **권고 누락:** Dependabot에 안 뜨는 권고가 있으니 핵심 라이브러리는 저장소 권고 페이지를 직접 확인합니다.
- **새 기능:** 자산 소유권을 바꾸는 기능은 이체 한도와 대기 시간을 두고 엽니다.

## 참고 자료

- crypto.news, Bittensor hack exposes missed patch (2026.12.31): https://crypto.news/bittensor-hack-risc-zero-missed-security-patch/
- Cryptonomist, Arisk links Bittensor exploit funds (2026.12.31): https://en.cryptonomist.ch/2026/12/31/bittensor-exploit/
- RISC Zero, GHSA-2hwm-f3w3-mqh4 (2026.12.15): https://github.com/risc0/risc0/security/advisories/GHSA-2hwm-f3w3-mqh4
- V. Stetsenko, Bittensor 사고 온체인 검증 (2026.12.31): https://github.com/VolodymyrStetsenko/bittensor-2026-12-30-incident-verification

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
