# [사고 기록] 반다이남코 그룹 (일본)

> 한 줄 요약: 건담 베이스 34.6만 명 등. 메일 발송 위탁사·물류 자회사 침해.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1026-BANDAI-NAMCO |
| 대상 | 반다이남코 그룹 (일본) |
| 구분 | 해외 게임사 |
| 발생일 | 10.26 |
| 공개일 | 10.26 |
| 유형 | - |
| 피해 | 건담 베이스 34.6만 명 등 |
| 원인 | 메일 발송 위탁사·물류 자회사 침해 |
| 피해 규모 | - |
| 공격 비용 | 중간 |
| 최초 침투 경로 (공격자 관점) | 협력사·클라우드 경유 |
| 무너진 통제 (실무 관점) | 협력사·클라우드 접근 |
| ATT&CK 초기 침투 | T1199 Trusted Relationship (추정 매핑) |
| 근거 | [국외(공식)] |
| 기록 기준일 | 2026-12-15 |

## 1. 사건 개요

- 반다이남코: 메일 발송사 유미루링크, 물류 자회사
- 공용 플랫폼 단일 장애 지점: 세가 페이브의 ALL.Net·Aime 서버 침해 하나로 세가뿐 아니라 반다이남코 태고의 달인 등 타사 아케이드 타이틀의 온라인 기능이 2주 넘게 멈췄습니다 [공식].

## 2. 공격 기법

- 유미루링크(Cuenote) 직원이 10월 16일 새벽 불법 접근을 확인했습니다. [공식] ([SmartScope, 유미루링크 정보 유출 영향 기업 정리 (2026.10.29)](https://smartscope.blog/blog/ymirlink-unauthorized-access-am-i-affected-details-approximately-2026/))
- 원인은 라이브러리·프로그램 취약점 악용이었습니다. [보도] ([SmartScope, 유미루링크 정보 유출 영향 기업 정리 (2026.10.29)](https://smartscope.blog/blog/ymirlink-unauthorized-access-am-i-affected-details-approximately-2026/))
- 지원·품질관리 담당자 자격증명과 로그인 세션을 빼내 다른 시스템에 로그인했습니다. [보도] ([SmartScope, 유미루링크 정보 유출 영향 기업 정리 (2026.10.29)](https://smartscope.blog/blog/ymirlink-unauthorized-access-am-i-affected-details-approximately-2026/))
- 악성 프로그램으로 DB를 내보내고 다른 시스템 인증도 시도했습니다. [보도] ([SmartScope, 유미루링크 정보 유출 영향 기업 정리 (2026.10.29)](https://smartscope.blog/blog/ymirlink-unauthorized-access-am-i-affected-details-approximately-2026/))
- 제2보 기준 49개 시스템, 누적 5,162만 건으로 피해 범위가 커졌습니다. [공식] ([SmartScope, 유미루링크 정보 유출 영향 기업 정리 (2026.10.29)](https://smartscope.blog/blog/ymirlink-unauthorized-access-am-i-affected-details-approximately-2026/))
- 건담 베이스 회원 34.6만 건은 이메일과 ID 관리용 내부 식별자가 유출됐습니다. [공식] ([SmartScope, 유미루링크 정보 유출 영향 기업 정리 (2026.10.29)](https://smartscope.blog/blog/ymirlink-unauthorized-access-am-i-affected-details-approximately-2026/))

## 3. 재발 방지 점검 포인트

- **발송 위탁사:** 메일 발송 솔루션의 라이브러리 패치 현황을 정기 확인합니다.
- **담당자 세션:** 지원 담당자 세션 하나로 다른 시스템에 들어가지 못하게 합니다.
- **위탁 데이터:** 발송사에는 발송에 필요한 항목만 넘기고 내부 식별자는 뺍니다.

## 참고 자료

- SmartScope, 유미루링크 정보 유출 영향 기업 정리 (2026.10.29): https://smartscope.blog/blog/ymirlink-unauthorized-access-am-i-affected-details-approximately-2026/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 2장·3.8·4.5
