# [사고 기록] ChatNode (AI 챗봇 제작 서비스, 미국)

> 한 줄 요약: 고객 DB·업로드 파일·대화·API 키 복사, 서비스 종료, 인원 미공개. DB와 저장소 무단 접근, 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1230-CHATNODE |
| 대상 | ChatNode (AI 챗봇 제작 서비스, 미국) |
| 구분 | 해외 |
| 발생일 | 12.6~12.22 |
| 공개일 | 12.30 |
| 유형 | 정보 유출 |
| 피해 | 고객 DB·업로드 파일·대화·API 키 복사, 서비스 종료, 인원 미공개 |
| 원인 | DB와 저장소 무단 접근, 경로 미공개 |
| 피해 규모 | 중간 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [보도] |
| 기록 기준일 | 2027-01-01 |

## 1. 사건 개요

- 12.6~12.22: 외부에서 서버 파일을 내려받았습니다. 12.20~12.21에는 DB를 복사했습니다. [보도]
- 12.23: 모든 이용자를 로그아웃시키고 비밀번호를 초기화했습니다. [보도]
- 12.29: 보안 위험이 계속된다며 서비스를 닫았습니다. 12.30 버몬트주에 신고했습니다. [보도]
- 12월 중순 홈페이지는 고객사가 3,500곳 이상이라고 소개했습니다. [보도]

## 2. 공격 기법

- 침투 방법은 미공개입니다. 고객이 맡긴 AI 키와 슬랙 토큰, 회사의 결제 연동 키도 노출됐을 수 있습니다. [보도] ([FrenchBreaches, ChatNode shuts down its services (2026.12.31)](https://frenchbreaches.com/en/blog/chatnode-ai-hack-theft-conversations-data-shutdown))
- 찾아본 곳: FrenchBreaches, CyberSIXT. 회사 안내문은 사이트가 닫혀 읽지 못함.

## 3. 재발 방지 점검 포인트

- **이용 기업:** ChatNode에 넣은 API 키와 슬랙 토큰을 폐기하고 홈페이지의 챗봇 코드를 지웁니다.
- **AI 챗봇:** 챗봇에 올린 사내 문서 목록을 관리하고 개인정보가 든 파일은 올리지 않습니다.
- **키 보관:** 고객 키는 DB와 다른 키 관리 서비스에서 암호화합니다.

## 참고 자료

- FrenchBreaches, ChatNode shuts down its services (2026.12.31): https://frenchbreaches.com/en/blog/chatnode-ai-hack-theft-conversations-data-shutdown
- CyberSIXT, ChatNode shuts down after hack (2026.12.31): https://cybersixt.com/originals/chatnode-shut-down-breach

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
