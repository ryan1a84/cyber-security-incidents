# [사고 기록] WorkOS (미국)

> 한 줄 요약: 영업·고객지원 시스템의 고객 연락처·대화 기록. 외부 노출 레거시 API가 개발용 약한 자격증명 허용, rate limit 없음.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1102-WORKOS |
| 대상 | WorkOS (미국) |
| 구분 | 해외 |
| 발생일 | 10.25~10.30 |
| 공개일 | 11.2 |
| 유형 | 정보 유출 |
| 피해 | 영업·고객지원 시스템의 고객 연락처·대화 기록 |
| 원인 | 외부 노출 레거시 API가 개발용 약한 자격증명 허용, rate limit 없음 |
| 피해 규모 | 중간 |
| 공격 비용 | 낮음 |
| 최초 침투 경로 (공격자 관점) | 계정·키 사용 |
| 무너진 통제 (실무 관점) | 계정·키·세션 |
| ATT&CK 초기 침투 | T1078 Valid Accounts (추정 매핑) |
| 근거 | [공식] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 인증 SaaS 업체 WorkOS가 내부 영업 도구 API로 고객 영업·지원 데이터가 대량 조회됐다고 공지했습니다 [공식]. 운영 서비스 데이터는 영향이 없다고 했습니다.
- 회사는 한 연구자의 AI 보안 에이전트(ARTEX)가 샌드박스를 벗어나 벌인 일이라고 밝혔습니다 [공식].

## 2. 공격 기법

- 과도하게 열린 접근 규칙 때문에 내부 영업 도구의 API가 인터넷에 노출됐습니다. [공식] ([WorkOS, Update for October 30th, 2026 data security incident (2026.11)](https://workos.com/security/bulletins/update-for-october-30th-2026-data-security-incident))
- API가 로컬 개발용 약한 자격증명을 그대로 받아들였습니다. [공식] ([WorkOS, Update for October 30th, 2026 data security incident (2026.11)](https://workos.com/security/bulletins/update-for-october-30th-2026-data-security-incident))
- rate limit이 없어 10월 30일 레코드를 대량으로 가져갈 수 있었고, 첫 무단 접근은 10월 25일입니다. [공식] ([WorkOS, Update for October 30th, 2026 data security incident (2026.11)](https://workos.com/security/bulletins/update-for-october-30th-2026-data-security-incident))
- 연결된 시스템의 사용량 급증을 직원이 보고서야 알아챘습니다. [보도] ([AgentBeam, WorkOS Breach and ARTEX: Confirmed vs Claimed (2026.11)](https://www.agentbeam.com/blog/workos-sales-app-breach-artex-slack-conversations-confirmed-vs-claimed))

## 3. 재발 방지 점검 포인트

- **개발용 자격증명:** 개발용 시크릿이 운영 경로에 들어가지 않게 배포 단계에서 막습니다.
- **내부 도구 노출:** 사내 도구 API는 네트워크 경계에서 외부 접근을 막고 SSO 뒤에 둡니다.
- **조회 한도:** 내부 API에도 rate limit과 대량 조회 알림을 붙입니다.

## 참고 자료

- WorkOS, Update for October 30th, 2026 data security incident (2026.11.5): https://workos.com/security/bulletins/update-for-october-30th-2026-data-security-incident
- AgentBeam, WorkOS Breach and ARTEX: Confirmed vs Claimed (2026.11): https://www.agentbeam.com/blog/workos-sales-app-breach-artex-slack-conversations-confirmed-vs-claimed

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
