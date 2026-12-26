# [사고 기록] Eclipse Adoptium (Temurin OpenJDK 배포, 오픈소스)

> 한 줄 요약: 서명 키 유출, JDK 17 목록 약 4분 변조, 다운로드 API 중단. 봇 계정으로 워크플로 변조, 공개 로그에 비밀값 출력.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1224-ECLIPSE-ADOPTIUM |
| 대상 | Eclipse Adoptium (Temurin OpenJDK 배포, 오픈소스) |
| 구분 | 해외 |
| 발생일 | 12.24 |
| 공개일 | 12.24 |
| 유형 | 공급망 |
| 피해 | 서명 키 유출, JDK 17 목록 약 4분 변조, 다운로드 API 중단 |
| 원인 | 봇 계정으로 워크플로 변조, 공개 로그에 비밀값 출력 |
| 피해 규모 | 큼 |
| 공격 비용 | 중간(추정) |
| 최초 침투 경로 (공격자 관점) | 계정·키 사용 (추정) |
| 무너진 통제 (실무 관점) | 배포 무결성 |
| ATT&CK 초기 침투 | T1078 Valid Accounts (추정 매핑) |
| 근거 | [보도] |
| 기록 기준일 | 2026-12-27 |

## 1. 사건 개요

- 자바 배포판 Temurin을 만드는 Eclipse Adoptium의 GitHub 봇 계정이 12월 24일 악용돼 서명 키 등 CI 비밀값이 공개 로그에 노출됐습니다. [보도]
- 공격자는 유출된 키로 서명해 JDK 17.0.21.1 리눅스 버전의 마켓플레이스 다운로드 주소를 외부 주소로 바꿨고, 약 4분 뒤 되돌렸습니다. 배포 파일 자체의 변조는 확인되지 않았습니다. [보도]
- Adoptium은 비밀값을 교체하고 다운로드 API를 내렸으며, 이 때문에 일부 프로젝트의 빌드가 실패했습니다. [보도]

## 2. 공격 기법

- 봇 계정 2개의 워크플로가 비밀값을 10진수 숫자로 바꿔 출력해 GitHub의 로그 가림 기능을 피했습니다. [보도] ([The Hacker News, Leaked Adoptium Key Used to Sign Temurin 17 Marketplace Listing with Altered Download URL (2026.12)](https://thehackernews.com/2026/12/leaked-adoptium-key-used-to-sign.html))
- 11개 저장소에 커밋 61건이 올라갔고 변경 요청은 리뷰 없이 병합됐습니다. 봇 계정이 탈취된 경위는 알려지지 않았습니다. [보도] ([The Hacker News, Leaked Adoptium Key Used to Sign Temurin 17 Marketplace Listing with Altered Download URL (2026.12)](https://thehackernews.com/2026/12/leaked-adoptium-key-used-to-sign.html))
- 찾아본 곳: The Hacker News, StepSecurity·SafeDep 분석 인용 보도.

## 3. 재발 방지 점검 포인트

- **봇 병합 차단:** 봇 계정이 연 변경 요청을 같은 봇이 병합하지 못하게 하고, 서명 키 접근은 사람 승인이 필요한 환경에 둡니다.
- **JDK 서명·해시 검증:** 빌드 파이프라인에서 JDK를 받을 때 공식 SHA-256과 GPG 서명을 확인합니다(setup-java는 verify-signature 사용).

## 참고 자료

- The Hacker News, Leaked Adoptium Key Used to Sign Temurin 17 Marketplace Listing with Altered Download URL (2026.12.25): https://thehackernews.com/2026/12/leaked-adoptium-key-used-to-sign.html

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
