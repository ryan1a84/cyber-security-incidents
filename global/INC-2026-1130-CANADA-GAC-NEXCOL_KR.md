# [사고 기록] 캐나다 글로벌사무부 (수출통제 허가 시스템 NEXCOL, 캐나다)

> 한 줄 요약: 개인·단체 약 4,600곳, 문서 약 12만 5천 건 영향. AI 도구를 쓴 공격자의 무단 활동, 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1130-CANADA-GAC-NEXCOL |
| 대상 | 캐나다 글로벌사무부 (수출통제 허가 시스템 NEXCOL, 캐나다) |
| 구분 | 해외 |
| 발생일 | 11.25 탐지 |
| 공개일 | 11.30 |
| 유형 | 정보 유출 |
| 피해 | 개인·단체 약 4,600곳, 문서 약 12만 5천 건 영향 |
| 원인 | AI 도구를 쓴 공격자의 무단 활동, 경로 미공개 |
| 피해 규모 | 큼 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [공식·보도] |
| 기록 기준일 | 2026-12-27 |

## 1. 사건 개요

- 11.25: 수출업체가 허가를 신청하는 NEXCOL에서 무단 활동을 찾았습니다. 서비스를 끊었다가 11.28 다시 열었습니다. [보도]
- 11.30 정부가 공개했습니다. 12.1 외교장관이 피해 규모를 밝혔고 당사자에게 직접 알렸습니다. [보도]
- 국방 채용 플랫폼도 표적이 됐습니다. 정부는 공격 주체를 밝히지 않았습니다. [보도]

## 2. 공격 기법

- 정부는 공격자가 AI 기반 도구를 쓴 것으로 보인다고 했습니다. 처음 들어온 방법은 미공개입니다. [보도] ([BankInfoSecurity, AI-Enabled Hackers Breach Canada's Export Control System (2026.12.01)](https://www.bankinfosecurity.com/ai-enabled-hackers-breach-canadas-export-control-system-a-33560))
- 찾아본 곳: BankInfoSecurity, Al Jazeera, CTC News.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 허가 신청 시스템은 첨부 문서를 별도 저장소로 옮기고 신청 서버에서 바로 읽지 못하게 합니다.
- **자동화 공격 탐지:** 짧은 시간에 여러 기능을 훑는 요청을 묶어서 경보로 받습니다.
- **수출업체:** 신청서에 적은 품목·거래처를 인용한 피싱에 대비합니다.

## 참고 자료

- BankInfoSecurity, AI-Enabled Hackers Breach Canada's Export Control System (2026.12.01): https://www.bankinfosecurity.com/ai-enabled-hackers-breach-canadas-export-control-system-a-33560
- Al Jazeera, Canada reveals 125,000 global affairs files were breached in cyberattacks (2026.12.02): https://aljazeera.com/news/2026/12/2/canada-reveals-125000-global-affairs-files-were-breached-in-cyberattacks

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
