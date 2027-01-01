# [사고 기록] Wesco (산업 유통, 미국)

> 한 줄 요약: ExfilSquad가 CRM 데이터 260만 건 탈취 주장. Wesco는 사고를 인정하되 민감정보 위험은 부인.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0811-WESCO |
| 대상 | Wesco (산업 유통, 미국) |
| 구분 | 해외 |
| 발생일 |  |
| 공개일 | 8.11 |
| 유형 | 정보 유출 |
| 피해 | CRM 데이터 유출 주장 260만 건, 회사는 민감정보 위험 낮다 함 |
| 원인 | 클라우드 CRM 데이터 탈취, 경로 미공개 |
| 피해 규모 | 작음 |
| 공격 비용 | 중간(추정) |
| 최초 침투 경로 (공격자 관점) | 협력사·클라우드 경유 (추정) |
| 무너진 통제 (실무 관점) | 협력사·클라우드 접근 (추정) |
| ATT&CK 초기 침투 | T1199 (추정) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 전기·통신 자재 유통사 Wesco는 제3자의 CRM 데이터 반출 주장을 알고 있으며 클라우드 CRM 업체와 대응했다고 밝혔습니다 [공식].
- 빨리 탐지했고 IT 시스템에서 랜섬웨어·악성코드는 없었으며, 카드·금융계좌 등 민감정보 위험은 없다고 봤습니다 [공식].

## 2. 공격 기법

- ExfilSquad는 고객·직원 개인정보, CRM 사용자 프로필, 신용·사업자 식별 정보, 인증 메타데이터 등 약 260만 건을 가져갔다고 주장하고 협상 기한이 지나자 공개했습니다. [주장] ([BleepingComputer, ExfilSquad 주장 후 Wesco 보안 사고 확인 (2026.8)](https://www.bleepingcomputer.com/news/security/wesco-confirms-security-incident-after-exfilsquad-claims-data-theft/))
- 보안업체들은 ExfilSquad가 설정이 느슨한 Microsoft Power Pages 데이터 테이블을 노려 왔다고 분석했지만, Wesco 사고와의 연관은 확인되지 않았습니다. [보도] ([BleepingComputer, ExfilSquad 주장 후 Wesco 보안 사고 확인 (2026.8)](https://www.bleepingcomputer.com/news/security/wesco-confirms-security-incident-after-exfilsquad-claims-data-theft/))
- 침투 방법·취약점 종류는 미공개.
- 찾아본 곳: BleepingComputer(회사 입장 인용), Privacy Guides 8월 둘째 주 정리.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 클라우드 CRM·고객 포털의 게스트(비인증) 접근 권한과 외부 공개 테이블을 점검합니다.
- **더 일찍 잡기:** CRM API의 대량 조회·내보내기를 기록하고 경보로 받습니다.

## 참고 자료

- BleepingComputer, Wesco confirms security incident after ExfilSquad claims data theft (2026.8.11): https://www.bleepingcomputer.com/news/security/wesco-confirms-security-incident-after-exfilsquad-claims-data-theft/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
