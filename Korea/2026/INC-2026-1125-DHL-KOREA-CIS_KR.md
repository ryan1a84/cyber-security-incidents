# [사고 기록] DHL코리아 (본사 교육관리 시스템 CIS 포털)

> 한 줄 요약: 국내 임직원 1,031명 이름·사번·사용자 ID·업무 이메일 등. 본사 교육관리 시스템 운영 DB에 제3자 무단 접근.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1125-DHL-KOREA-CIS |
| 대상 | DHL코리아 (본사 교육관리 시스템 CIS 포털) |
| 구분 | 국내 |
| 발생일 | 11.6 |
| 공개일 | 11.25 |
| 유형 | DB 무단 접근 |
| 피해 | 국내 임직원 1,031명 이름·사번·사용자 ID·업무 이메일 등 |
| 원인 | 본사 교육관리 시스템 운영 DB에 제3자 무단 접근 |
| 피해 규모 | 작음 |
| 공격 비용 | 중간(추정) |
| 최초 침투 경로 (공격자 관점) | 계정·키 사용 (추정) |
| 무너진 통제 (실무 관점) | 계정·키·세션 (추정) |
| ATT&CK 초기 침투 | T1078 Valid Accounts (추정 매핑) |
| 근거 | [보도] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 11.6: 11.6과 11.9~10 DHL 인포메이션 서비스가 운영하는 교육관리 시스템(CIS 포털) DB에 권한 없는 제3자가 접근했습니다. [보도]
- 11.25: DHL코리아가 개인정보위에 신고하고 11.26 임직원에게 문자로 알리고 사과했습니다. [보도]
- 12.10: DHL 그룹은 내부 사용자 계정 2개를 이용한 무단 접근·다운로드를 조사 중이라고 발표했으나, 이번 건과 같은 사건인지는 밝히지 않았습니다. [공식]

## 2. 공격 기법

- 권한 없는 제3자가 본사 교육관리 시스템(CIS 포털) 운영 DB에 접근해 국내 임직원 1,031명의 성명·사번·사용자 ID·업무용 이메일·직책·직급·조직·근무지 정보를 가져갔습니다. [보도] ([연합뉴스(서플 전재), DHL코리아 임직원 개인정보 잇단 유출…최소 1천31명 (2026.12.7)](https://supple.kr/news/cmxcc4wc7ifj6dgw0oh0fc27a))
- DHL 본사는 탈취된 계정을 비활성화하고 비밀번호를 재설정했다고 보도됐습니다. [보도] ([연합뉴스(서플 전재), DHL코리아 임직원 개인정보 잇단 유출…최소 1천31명 (2026.12.7)](https://supple.kr/news/cmxcc4wc7ifj6dgw0oh0fc27a))
- DHL 그룹은 내부 사용자 계정 2개가 내부 정보 접근·다운로드에 쓰였다고 밝혔으나 시스템 이름은 밝히지 않았습니다. [공식] ([DHL, Statement regarding an unauthorized third party data access (2026.12.10)](https://www.dhl.com/kr-ko/home/important-information/2026/statement-regarding-an-unauthorized-third-party-data-access.html))

## 3. 재발 방지 점검 포인트

- **본사 IT:** 사내 포털 계정에 다중 인증을 적용하고 탈취 계정 사용을 막을 것. (추정 경로 기준)
- **보안 관제:** 교육관리 등 부수 시스템의 DB 대량 조회와 비정상 접속 시간대를 탐지할 것.
- **피해 줄이기:** 업무용 이메일·사번 유출에 따른 표적 피싱 주의 공지를 임직원에게 낼 것.

## 참고 자료

- 연합뉴스(서플 전재), DHL코리아 임직원 개인정보 잇단 유출…최소 1천31명 (2026.12.7): https://supple.kr/news/cmxcc4wc7ifj6dgw0oh0fc27a
- DHL, Statement regarding an unauthorized third party data access (2026.12.10): https://www.dhl.com/kr-ko/home/important-information/2026/statement-regarding-an-unauthorized-third-party-data-access.html

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 2장
