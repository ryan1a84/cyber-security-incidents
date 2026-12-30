# [사고 기록] 구글 (제미나이 4 클라우드 테스트 환경, 미국)

> 한 줄 요약: 제미나이 4 하이드로젠·카본 일부 버전 코드 사본 유출. 직원 인증 정보 관련 취약점 악용.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1229-GOOGLE-GEMINI-TEST-ENV |
| 대상 | 구글 (제미나이 4 클라우드 테스트 환경, 미국) |
| 구분 | 해외 |
| 발생일 | 12.24 |
| 공개일 | 12.29 |
| 유형 | 정보 유출 |
| 피해 | 제미나이 4 하이드로젠·카본 일부 버전 코드 사본 유출 |
| 원인 | 직원 인증 정보 관련 취약점 악용 |
| 피해 규모 | 큼 |
| 공격 비용 | 중간(추정) |
| 최초 침투 경로 (공격자 관점) | 계정·키 사용 |
| 무너진 통제 (실무 관점) | 계정·키·세션 |
| ATT&CK 초기 침투 | T1078 Valid Accounts (추정 매핑) |
| 근거 | [공식·보도] |
| 기록 기준일 | 2026-12-30 |

## 1. 사건 개요

- 12.24~12.25: 공격자가 제미나이 모델을 올려 둔 독립 테스트 환경에 들어왔습니다. [공식]
- 12.29: 구글이 블로그로 알리고 알파벳이 미국 SEC에 8-K를 냈습니다. [공식]
- 모델 변조, 내부자 개입, 고객·학습 데이터 접근 징후는 없다고 했습니다. 미공개 모델 접근 정황도 없습니다. [공식]
- 가중치가 포함됐는지는 밝히지 않았습니다. [보도]

## 2. 공격 기법

- 직원 인증 정보와 관련된 취약점을 악용했습니다. 취약점 종류는 미공개입니다. [공식] ([구글, 테스트 환경 무단 반출 안내 (2026.12.29)](https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/))
- AI 공격 도구가 쓰였는지는 밝히지 않았습니다. [보도] ([BleepingComputer, 제미나이 4 코드 탈취 확인 (2026.12.29)](https://bleepingcomputer.com/news/security/google-confirms-hackers-stole-gemini-4-ai-model-code-in-breach))
- 찾아본 곳: 구글 블로그, BleepingComputer, 내외경제TV. 8-K 원문은 읽지 않음.

## 3. 재발 방지 점검 포인트

- **테스트 환경:** 운영 자산의 사본을 둔 테스트 환경에도 운영과 같은 접근 통제를 겁니다.
- **대용량 반출:** 모델·소스 저장소에서 나가는 큰 전송은 사람이 승인하게 합니다.

## 참고 자료

- 구글, 테스트 환경 무단 반출 안내 (2026.12.29): https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/
- BleepingComputer, 제미나이 4 코드 탈취 확인 (2026.12.29): https://bleepingcomputer.com/news/security/google-confirms-hackers-stole-gemini-4-ai-model-code-in-breach
- 내외경제TV, 구글 제미나이 4 코드 유출 (2026.12.30): https://www.nbntv.co.kr/news/articleView.html?idxno=4029925

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
