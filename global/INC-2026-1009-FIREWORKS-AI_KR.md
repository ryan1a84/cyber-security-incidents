# [사고 기록] Fireworks AI 경유 (Uber·Notion·Cursor 등) (미국)

> 한 줄 요약: Uber 기사 약 15만 명(면허 정보·이미지), Notion AI 대화 기록. AI 추론 업체 내부 자격증명 탈취 후 고객사 데이터 접근. 무보존 약속 데이터도 유출.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1009-FIREWORKS-AI |
| 대상 | Fireworks AI 경유 (Uber·Notion·Cursor 등) (미국) |
| 구분 | 해외 |
| 발생일 | 8.3~10.7 (1차), 10.23~10.30 (2차) |
| 공개일 | 10.9 |
| 유형 | 공급망 |
| 피해 | Uber 기사 약 15만 명(면허 정보·이미지), Notion AI 대화 기록 |
| 원인 | AI 추론 업체 내부 자격증명 탈취 후 고객사 데이터 접근. 무보존 약속 데이터도 유출 |
| 피해 규모 | 큼 |
| 공격 비용 | 중간 |
| 최초 침투 경로 (공격자 관점) | 협력사·클라우드 경유 |
| 무너진 통제 (실무 관점) | 협력사·클라우드 접근 |
| ATT&CK 초기 침투 | T1199 Trusted Relationship (추정 매핑) |
| 근거 | [공식·보도] |
| 기록 기준일 | 2026-12-24 |

## 1. 사건 개요

- AI 추론 업체 Fireworks AI가 10월 9일 보안 공지를 내고, 이후 두 건의 침해로 고객사 비밀값·데이터셋·과금 정보가 접근됐다고 밝혔습니다 [공식].
- 고객사 Uber는 기사 면허 정보, Notion은 일부 사용자의 AI 대화 기록 유출을 확인했습니다 [보도]. 텍사스 신고 기준 Uber 피해는 149,346명입니다 [보도].
- 연쇄 피해: 홀로라이브 운영사 COVER(일본)가 12.23 Notion AI에 넣은 업무 텍스트 784건(고객 12건 포함) 유출 가능성을 공지했습니다. 10.5~10.24 입력분입니다. [공식]

## 2. 공격 기법

- 1차 사고(8.3~10.7)는 탈취한 Fireworks 자격증명과 서비스 취약점으로 플랫폼을 악용한 건입니다. [공식] ([Fireworks AI, October 2026 security incident update (2026.10)](https://fireworks.ai/security/bulletins/october-2026-security-incident-update))
- 2차 사고는 R&D 장비를 호스팅하던 제3자 클라우드 업체가 10월 23일 뚫리면서 개발 장비와 운영 시스템 일부까지 닿은 건입니다. [공식] ([Fireworks AI, October 2026 security incident update (2026.10)](https://fireworks.ai/security/bulletins/october-2026-security-incident-update))
- 공격자는 일부 고객 계정의 평가 작업 환경변수에 든 API 키·토큰을 가져갔고, Fireworks는 금전 목적 그룹의 LLM 재판매(LLMJacking)와 연결된다고 봤습니다. [공식] ([Fireworks AI, October 2026 security incident update (2026.10)](https://fireworks.ai/security/bulletins/october-2026-security-incident-update))
- Uber는 업체가 내부 자격증명을 도둑맞아 Uber 데이터에 접근됐다고 10월 9일 통보받았다고 밝혔습니다. [공식] ([TechCrunch, Uber confirms hackers stole thousands of drivers' license information in data breach (2026.11)](https://techcrunch.com/2026/11/13/uber-confirms-hackers-stole-thousands-of-drivers-license-information-in-data-breach/))
- Notion 데이터는 계약상 무보존(ZDR)이었는데도 업체 환경에 남아 있다 빠져나갔습니다. [보도] ([Panorays, Uber Data Breach via Fireworks AI (2026.11)](https://panorays.com/blog/uber-data-breach/))
- Cursor는 이 사고로 노출된 키 때문에 확장 마켓에 가짜 Claude Code 확장이 올라갔습니다. [보도] ([IANS, Notion chat transcripts, Uber drivers' data exposed in Fireworks AI breach (2026.11)](https://www.ians.com/news/notion-chat-transcripts-uber-drivers-data-exposed-in-fireworks-ai-breach))

## 3. 재발 방지 점검 포인트

- **AI 벤더 데이터:** 추론 업체에 보내는 데이터의 실제 보존 여부를 계약서가 아니라 점검으로 확인합니다.
- **벤더 키:** 벤더에 맡긴 API 키는 범위를 좁히고, 벤더 사고 통보 즉시 일괄 교체하는 절차를 둡니다.
- **연쇄 확인:** 같은 벤더를 쓰는 서비스 목록을 미리 만들어 영향 범위를 빨리 잡습니다.

## 참고 자료

- Fireworks AI, October 2026 security incident update (2026.10~11): https://fireworks.ai/security/bulletins/october-2026-security-incident-update
- TechCrunch, Uber confirms hackers stole thousands of drivers' license information in data breach (2026.11.13): https://techcrunch.com/2026/11/13/uber-confirms-hackers-stole-thousands-of-drivers-license-information-in-data-breach/
- IANS, Notion chat transcripts, Uber drivers' data exposed in Fireworks AI breach (2026.11): https://www.ians.com/news/notion-chat-transcripts-uber-drivers-data-exposed-in-fireworks-ai-breach
- Panorays, Uber Data Breach via Fireworks AI (2026.11): https://panorays.com/blog/uber-data-breach/
- COVER 공지 (2026.12.23): https://cover-corp.com/news/detail/c2026122301

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
