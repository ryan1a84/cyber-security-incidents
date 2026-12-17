# [사고 기록] Heights Finance (소비자 대출, 미국)

> 한 줄 요약: 73만 명 SSN·계좌·운전면허 번호 유출. 외부 업체가 운영하는 클라우드 플랫폼 침해.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0814-HEIGHTS-FINANCE |
| 대상 | Heights Finance (소비자 대출, 미국) |
| 구분 | 해외 |
| 발생일 | 2026.5 |
| 공개일 | 8.14 |
| 유형 | 정보 유출 |
| 피해 | 73만 명 SSN·계좌·운전면허 번호 유출 |
| 원인 | 외부 업체가 운영하는 클라우드 플랫폼 침해 |
| 피해 규모 | 큼 |
| 공격 비용 | 중간(추정) |
| 최초 침투 경로 (공격자 관점) | 협력사·클라우드 경유 |
| 무너진 통제 (실무 관점) | 협력사·클라우드 접근 (추정) |
| ATT&CK 초기 침투 | T1199 (추정) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 사우스캐롤라이나 소비자 대출사 Heights Finance가 텍사스 규제기관에 734,828명 정보 유출을 신고했습니다 [공식]. 5월에 뚫린 외부 클라우드 플랫폼이 경로입니다.

## 2. 공격 기법

- 공격자가 고객 데이터 일부를 보관하던, 제3자가 호스팅하는 클라우드 플랫폼에 접근했고 회사는 5월 7일 이를 발견했습니다. [공식] ([The Record, Nearly 750k had financial info, SSNs leaked in South Carolina loan company breach (2026.08)](https://therecord.media/financial-info-leak-debt-consolidator))
- 유출 항목은 주소·계좌·라우팅 번호·SSN·납세자번호·운전면허/주 신분증 번호·상담 중 공유한 정보입니다. [공식] ([The Record, Nearly 750k had financial info, SSNs leaked in South Carolina loan company breach (2026.08)](https://therecord.media/financial-info-leak-debt-consolidator))
- 클라우드 플랫폼에 어떻게 접근했는지는 밝히지 않았습니다. [보도] ([The Record, Nearly 750k had financial info, SSNs leaked in South Carolina loan company breach (2026.08)](https://therecord.media/financial-info-leak-debt-consolidator))

## 3. 재발 방지 점검 포인트

- **외부 클라우드 플랫폼:** 위탁 플랫폼 계정에 MFA·IP 제한을 걸고 접근 로그를 회사가 직접 받아 봅니다.
- **데이터 줄이기:** 상담 기록에 섞여 들어간 SSN·계좌 정보를 마스킹하고 보관 기간을 정합니다.
- **통지:** 발견(5.7)에서 신고(8월)까지 걸린 시간을 줄이도록 위탁사 사고 통보 조건을 계약에 넣습니다.

## 참고 자료

- The Record, Nearly 750k had financial info, SSNs leaked in South Carolina loan company breach (2026.08.17): https://therecord.media/financial-info-leak-debt-consolidator

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
