# [사고 기록] 바이낸스 (가상자산 거래소, 글로벌)

> 한 줄 요약: 약 63억 달러 탈취, 약 28.5억 달러 동결·차단. 개발자 PC 감염(변조 패키지·가짜 채용 과제)→배포 자격증명 탈취.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1029-BINANCE |
| 대상 | 바이낸스 (가상자산 거래소, 글로벌) |
| 구분 | 해외 |
| 발생일 | 10.29 (최초 감염 2026.6) |
| 공개일 | 10.29 |
| 유형 | 가상자산 탈취 |
| 피해 | 약 63억 달러 탈취, 약 28.5억 달러 동결·차단 |
| 원인 | 개발자 PC 감염(변조 패키지·가짜 채용 과제)→배포 자격증명 탈취 |
| 피해 규모 | 큼 |
| 공격 비용 | 중간(추정) |
| 최초 침투 경로 (공격자 관점) | 계정·키 사용 (추정) |
| 무너진 통제 (실무 관점) | 계정·키·세션 (추정) |
| ATT&CK 초기 침투 | T1078 (추정) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 10월 29일 20:05 UTC부터 약 20분 동안 10개 블록체인에서 약 63억 달러가 빠져나갔고, 바이낸스가 같은 날 침해를 확인했습니다 [보도].
- 11월 3일 사후 분석을 냈고, 동결·차단액은 약 28.5억 달러로 집계했습니다 [보도].
- TRM·Chainalysis는 북한 TraderTraitor(Lazarus)로 봤고 FBI도 북한 소행으로 지목했습니다 [보도].

## 2. 공격 기법

- 6월 엔지니어가 AI 코딩 도구를 설치하다 변조된 패키지를 받았습니다. 기기는 바꿨지만 지갑팀 정보는 이미 넘어갔습니다. [보도] ([Cointelegraph, Binance 사후 분석(가짜 채용 면접·변조 AI 도구) 보도 (2026.11.3)](https://cointelegraph.com/news/binance-fake-job-interviews-compromised-ai-tool-hack))
- 9월 채용 담당자로 위장한 공격자가 코딩 과제로 꾸민 악성 파일을 보내 엔지니어 PC를 감염시켰습니다. [보도] ([Cointelegraph, Binance 사후 분석(가짜 채용 면접·변조 AI 도구) 보도 (2026.11.3)](https://cointelegraph.com/news/binance-fake-job-interviews-compromised-ai-tool-hack))
- 10월 20일 감염 PC와 사내 AI 도구로 엔지니어 두 명의 시스템에 더 들어가 배포 자격증명을 얻었습니다. [보도] ([Cointelegraph, Binance 사후 분석(가짜 채용 면접·변조 AI 도구) 보도 (2026.11.3)](https://cointelegraph.com/news/binance-fake-job-interviews-compromised-ai-tool-hack))
- 10월 29일 지갑 인프라에 악성코드를 심고 내부 지갑 서명 서비스로 정상 출금 절차 밖에서 자금을 옮겼습니다. 출금 중단 뒤에도 EIP-7702 권한으로 이체가 이어졌습니다. [보도] ([Cointelegraph, Binance 사후 분석(가짜 채용 면접·변조 AI 도구) 보도 (2026.11.3)](https://cointelegraph.com/news/binance-fake-job-interviews-compromised-ai-tool-hack))
- 바이낸스는 지갑 개인키 유출 증거는 없고 "한 번 클릭으로 된 공격이 아니"라고 했습니다. [공식] ([BleepingComputer, Binance links $6.3 billion crypto theft to compromised DevOps laptop (2026.10.30)](https://bleepingcomputer.com/news/security/binance-links-63-billion-crypto-theft-to-compromised-devops-laptop))

## 3. 재발 방지 점검 포인트

- **개발자 PC:** 채용 과제·외부 패키지는 격리 환경에서만 열고, 지갑팀 PC에 패키지 설치 허용 목록을 둡니다. (추정 경로 기준)
- **배포 자격증명:** 배포 자격증명을 짧은 수명 토큰으로 바꾸고 지갑 인프라 배포엔 다른 사람 승인을 받게 합니다.
- **서명 서비스:** 정상 출금 경로 밖 서명 요청과 단시간 대량 이체를 자동으로 막습니다.

## 참고 자료

- BleepingComputer, Binance links $6.3 billion crypto theft to compromised DevOps laptop (2026.10.30): https://bleepingcomputer.com/news/security/binance-links-63-billion-crypto-theft-to-compromised-devops-laptop
- Cointelegraph, Binance 사후 분석(가짜 채용 면접·변조 AI 도구) 보도 (2026.11.3): https://cointelegraph.com/news/binance-fake-job-interviews-compromised-ai-tool-hack

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
