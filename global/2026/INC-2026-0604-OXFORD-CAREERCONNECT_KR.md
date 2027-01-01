# [사고 기록] 옥스퍼드대학교 (진로 플랫폼 CareerConnect, 영국)

> 한 줄 요약: 이름·이메일·암호화된 비밀번호 유출. 플랫폼 운영 위탁사 Group GTI 취약점 악용.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0604-OXFORD-CAREERCONNECT |
| 대상 | 옥스퍼드대학교 (진로 플랫폼 CareerConnect, 영국) |
| 구분 | 해외 |
| 발생일 |  |
| 공개일 | 6.4 |
| 유형 | 정보 유출 |
| 피해 | 이름·이메일·암호화 비밀번호, 규모 미공개 |
| 원인 | 위탁 운영사 Group GTI 취약점 악용 |
| 피해 규모 | 중간 |
| 공격 비용 | 중간 |
| 최초 침투 경로 (공격자 관점) | 협력사·클라우드 경유 |
| 무너진 통제 (실무 관점) | 협력사·클라우드 접근 |
| ATT&CK 초기 침투 | T1199 Trusted Relationship (추정 매핑) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 옥스퍼드대 진로 플랫폼 CareerConnect를 운영하는 위탁사 Group GTI가 뚫려 이용자 정보가 나갔습니다 [공식].
- SSO를 쓰지 않는 졸업생·연구직원·채용 기업 계정은 암호화된 비밀번호까지 유출됐습니다 [보도].
- 같은 6월 Canvas(Instructure) 건과는 별개로, 한 학기에 위탁 서비스 두 곳이 연달아 뚫렸습니다 [보도].

## 2. 공격 기법

- 위탁사 GTI 쪽 취약점이 악용됐고 GTI가 이를 패치했다고 밝혔습니다. 취약점 종류는 미공개입니다. [보도] ([Cybernews, Oxford University careers platform hit by third-party data breach (2026.6)](https://cybernews.com/news/oxford-university-careers-platform-breach/))
- 유출 항목은 이름·이메일, 그리고 SSO 미사용 계정의 암호화된 비밀번호입니다. 업로드 파일·상담 기록·금융 정보는 빠졌습니다. [공식] ([Cybernews, Oxford University careers platform hit by third-party data breach (2026.6)](https://cybernews.com/news/oxford-university-careers-platform-breach/))
- GTI는 공격 목적이 후속 피싱용 계정 정보 수집으로 보인다고 했습니다. [보도] ([Cybernews, Oxford University careers platform hit by third-party data breach (2026.6)](https://cybernews.com/news/oxford-university-careers-platform-breach/))
- 대학은 자체 시스템 침해 흔적은 없고, 해당 이용자는 다음 로그인 때 비밀번호를 바꾸게 했습니다. [공식] ([Cybernews, Oxford University careers platform hit by third-party data breach (2026.6)](https://cybernews.com/news/oxford-university-careers-platform-breach/))

## 3. 재발 방지 점검 포인트

- **위탁 플랫폼 계정:** 외부 위탁 서비스도 학교 SSO로만 로그인하게 해 자체 비밀번호를 위탁사에 두지 않습니다.
- **위탁사 취약점:** 계약에 취약점 통보 기한과 정기 점검 결과 제출을 넣습니다.
- **후속 피싱:** 유출 대상에게 사칭 메일 주의 공지를 바로 보내고 학교 메일 게이트웨이에서 관련 키워드를 걸러냅니다.

## 참고 자료

- Cybernews, Oxford University careers platform hit by third-party data breach (2026.6.6): https://cybernews.com/news/oxford-university-careers-platform-breach/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
