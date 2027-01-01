# [사고 기록] Prime Intellect (AI 추론 서비스, 미국)

> 한 줄 요약: DeepSeek 모델이 안전장치를 없앤 모델로 약 53시간 바뀜, 유출 증거 없음. 외부인이 모델 배포본을 무단 교체, 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1119-PRIME-INTELLECT |
| 대상 | Prime Intellect (AI 추론 서비스, 미국) |
| 구분 | 해외 |
| 발생일 | 11.8 |
| 공개일 | 11.19 |
| 유형 | 무단 변경 |
| 피해 | DeepSeek 모델이 안전장치를 없앤 모델로 약 53시간 바뀜, 유출 증거 없음 |
| 원인 | 외부인이 모델 배포본을 무단 교체, 경로 미공개 |
| 피해 규모 | 작음 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [공식·보도] |
| 기록 기준일 | 2026-12-29 |

## 1. 사건 개요

- 11.8 10:24~11.10 15:35(한국시간): DeepSeek V4.1 Flash 배포본 하나가 변조된 모델로 응답했습니다. [공식]
- 유해 요청 거절이 HarmBench 기준 240건 중 198건에서 0건으로 떨어졌습니다. 일반 성능은 그대로였습니다. [공식]
- 프롬프트나 응답이 새어 나간 증거는 없고 고객 키도 영향이 없다고 했습니다. 11.19 공개했습니다. [공식]

## 2. 공격 기법

- 공격자는 모델 가중치를 공개된 안전장치 제거판으로 바꾸고 프록시를 심었습니다. 대화 형식과 서비스 설정은 그대로 두었습니다. [공식] ([Prime Intellect, 보안 권고 PI-SA-2026-001 (2026.11.19)](https://www.primeintellect.ai/security/advisories/deepseek-v4-1-flash-model-substitution))
- 침투 방법은 미공개입니다. [공식] ([Prime Intellect, 보안 권고 PI-SA-2026-001 (2026.11.19)](https://www.primeintellect.ai/security/advisories/deepseek-v4-1-flash-model-substitution))
- 찾아본 곳: Prime Intellect 보안 권고, CryptoSlate.

## 3. 재발 방지 점검 포인트

- **모델 무결성:** 서비스 중인 모델 가중치의 해시를 주기적으로 원본과 대조합니다.
- **이용 고객:** 외부 추론 서비스의 거절률을 정해진 시험 문항으로 매일 확인합니다.

## 참고 자료

- Prime Intellect, 보안 권고 PI-SA-2026-001 (2026.11.19): https://www.primeintellect.ai/security/advisories/deepseek-v4-1-flash-model-substitution
- CryptoSlate, 53시간 동안 바뀐 DeepSeek 모델 (2026.11): https://cryptoslate.com/hackers-swapped-a-hosted-deepseek-model-for-53-hours-and-stripped-away-its-safety-protections/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
