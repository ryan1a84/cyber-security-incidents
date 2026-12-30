# [사고 기록] IronWorm npm 공급망 공격 (패키지 37개, 여러 나라)

> 한 줄 요약: 탈취 계정으로 npm 패키지 37개에 Rust 정보탈취 웜 배포. eBPF 루트킷·Tor C2, AI·클라우드 키 노림.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0604-IRONWORM-NPM |
| 대상 | IronWorm npm 공급망 공격 (패키지 37개, 여러 나라) |
| 구분 | 해외 |
| 발생일 |  |
| 공개일 | 6.3 |
| 유형 | 공급망 |
| 피해 | npm 패키지 37개 감염, 개발자·CI 자격증명 탈취 |
| 원인 | npm 계정 탈취, 훔친 토큰으로 자가 전파 |
| 피해 규모 | 큼 |
| 공격 비용 | 중간 |
| 최초 침투 경로 (공격자 관점) | 계정·키 사용 |
| 무너진 통제 (실무 관점) | 배포 무결성 |
| ATT&CK 초기 침투 | T1078 Valid Accounts (추정 매핑) |
| 근거 | [국외(보도)] |
| 기록 기준일 | 2026-12-30 |

## 1. 사건 개요

- 탈취된 npm 계정 'asteroiddao'에서 시작한 IronWorm이 패키지 37개에 퍼졌습니다 [보도].
- 설치 시 Rust 바이너리가 돌아 개발자 PC와 CI의 클라우드·AI 서비스 키를 훔치고, 그 키로 피해자 패키지를 다시 감염시킵니다 [보도].
- 같은 시기 Miasma 웜(레드햇·마이크로소프트 건)과 함께 6월 npm 생태계를 휩쓴 자가 전파형 공격입니다 [보도].

## 2. 공격 기법

- 감염 버전은 `preinstall`로 Rust ELF 바이너리를 실행했고, 계정이 어떻게 탈취됐는지는 밝혀지지 않았습니다. [보도] ([BleepingComputer, New IronWorm malware hits 36 packages in npm supply-chain attack (2026.6)](https://www.bleepingcomputer.com/news/security/new-ironworm-malware-hits-36-packages-in-npm-supply-chain-attack/))
- JFrog는 6월 3일 탈취된 계정의 패키지가 모두 악성 버전으로 다시 올라왔다고 공개했고, 지표 표에 패키지 37개를 실었습니다. 첫 언론 보도는 36개로 셌습니다. [보도] ([JFrog, IronWorm: Shai-Hulud's rustier cousin (2026.6.3)](https://research.jfrog.com/post/iron-worm-shai-hulud-rustier-cousin/))
- 환경변수 86개와 자격증명 파일 20종(OpenAI·AWS·Anthropic·npm 키, Vault 설정, SSH 키, Exodus 지갑)을 노리고, eBPF 커널 루트킷으로 숨어 Tor로 통신합니다. [보도] ([BleepingComputer, New IronWorm malware hits 36 packages in npm supply-chain attack (2026.6)](https://www.bleepingcomputer.com/news/security/new-ironworm-malware-hits-36-packages-in-npm-supply-chain-attack/))
- 훔친 npm 자격증명과 Trusted Publishing 워크플로 비밀값으로 피해자 패키지의 감염 버전을 올려 퍼집니다. [보도] ([BleepingComputer, New IronWorm malware hits 36 packages in npm supply-chain attack (2026.6)](https://www.bleepingcomputer.com/news/security/new-ironworm-malware-hits-36-packages-in-npm-supply-chain-attack/))
- 커밋 작성자를 "claude"로, 시각을 최대 13년 전으로 꾸며 추적을 흐렸습니다. [보도] ([BleepingComputer, New IronWorm malware hits 36 packages in npm supply-chain attack (2026.6)](https://www.bleepingcomputer.com/news/security/new-ironworm-malware-hits-36-packages-in-npm-supply-chain-attack/))

## 3. 재발 방지 점검 포인트

- **배포 계정:** npm 배포 계정에 2단계 인증을 강제하고, 배포는 개인 토큰이 아닌 보호된 CI 워크플로로만 합니다.
- **설치 스크립트:** 빌드·개발 환경에서 `preinstall` 등 설치 스크립트를 기본 차단합니다.
- **키 노출 최소화:** CI 러너·개발 PC 환경변수에 장기 클라우드·AI 키를 두지 않고 단기 토큰으로 바꿉니다.

## 참고 자료

- BleepingComputer, New IronWorm malware hits 36 packages in npm supply-chain attack (2026.6.4): https://www.bleepingcomputer.com/news/security/new-ironworm-malware-hits-36-packages-in-npm-supply-chain-attack/
- JFrog, IronWorm: Shai-Hulud's rustier cousin (2026.6.3): https://research.jfrog.com/post/iron-worm-shai-hulud-rustier-cousin/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
