# [사고 기록] 한국거래소 (KIND)

> 한 줄 요약: 138명. 공시시스템 악성코드, 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1127-KRX-KIND |
| 대상 | 한국거래소 (KIND) |
| 구분 | 국내 |
| 발생일 | 11.27 |
| 공개일 | 11.27 |
| 유형 | 악성코드 삽입 |
| 피해 | 138명 |
| 원인 | 공시시스템 악성코드, 경로 미공개 |
| 피해 규모 | 작음 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 웹·API 직접 공략 (추정) |
| 무너진 통제 (실무 관점) | 인증·인가 (추정) |
| ATT&CK 초기 침투 | T1190 Exploit Public-Facing Application (추정 매핑) |
| 근거 | [공식] |
| 기록 기준일 | 2026-12-15 |

## 1. 사건 개요

- 보고서 3.8에는 '대신증권·삼성증권·한국거래소' 항목에 함께 정리돼 있습니다. 세 곳 모두 취약점 유형은 공개하지 않았습니다.
- 한국거래소: KIND에 악성코드가 삽입됐습니다 [공식].

## 2. 공격 기법

- 악성코드로 등록 사용자의 이름·전화번호를 조회한 흔적이 남았습니다. [보도] ([코리아헤럴드, KRX listing disclosure system hit by cyberattack (2026.11.30)](https://www.koreaherald.com/article/10954028))
- 문서·파일을 가져간 정황은 없다고 관계자가 전했습니다. [보도] ([코리아헤럴드, KRX listing disclosure system hit by cyberattack (2026.11.30)](https://www.koreaherald.com/article/10954028))
- KIND에는 공시 담당 상장사 직원의 연락처가 저장돼 있습니다. [보도] ([코리아헤럴드, KRX listing disclosure system hit by cyberattack (2026.11.30)](https://www.koreaherald.com/article/10954028))
- 11월 28일부터 금융당국·금융보안원이 3일간 현장 검사를 했습니다. [보도] ([코리아헤럴드, KRX listing disclosure system hit by cyberattack (2026.11.30)](https://www.koreaherald.com/article/10954028))
- 거래소는 접근 경로 차단 뒤 공시시스템 취약점을 점검해 패치했습니다. [공식] ([바이라인네트워크, 한국거래소 해킹으로 138명 유출 (2026.11.30)](https://byline.network/2026/11/1130-4/))

## 3. 재발 방지 점검 포인트

- **원인 미공개:** KIND 서버의 변조 파일과 외부 접근 경로부터 점검합니다.
- **연락처 조회:** 공시 담당자 연락처 대량 조회를 경보합니다.

## 참고 자료

- 코리아헤럴드, KRX listing disclosure system hit by cyberattack (2026.11.30): https://www.koreaherald.com/article/10954028
- 바이라인네트워크, 한국거래소 해킹으로 138명 유출 (2026.11.30): https://byline.network/2026/11/1130-4/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 2장·3.8·4.5
