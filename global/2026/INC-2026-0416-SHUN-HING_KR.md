# [사고 기록] Shun Hing Group (파나소닉 유통, 홍콩)

> 한 줄 요약: 무단 접근·시스템 손상, 고객 연락처 유출 가능성. 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0416-SHUN-HING |
| 대상 | Shun Hing Group (파나소닉 유통, 홍콩) |
| 구분 | 해외 |
| 발생일 | - |
| 공개일 | 4.16 |
| 유형 | 정보 유출 |
| 피해 | 고객 이름·전화·이메일·주소 유출 가능성 |
| 원인 | 외부 공격으로 무단 접근·시스템 손상, 경로 미공개 |
| 피해 규모 | 작음 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 홍콩에서 파나소닉 제품을 유통하는 Shun Hing Group이 사이버 공격으로 무단 접근과 시스템 손상이 있었다고 공지했습니다 [공식]. LockBit이 공격을 주장했습니다 [주장].

## 2. 공격 기법

- 최근 시스템 무단 접근과 손상을 탐지했고, 이름·전화번호·이메일·주소가 영향받았을 수 있다고 밝혔습니다. 범위는 조사 중입니다. [공식] ([Shun Hing Group, Shun Hing Group Cybersecurity Incident Notice (2026.4.16)](https://www.panasonic.hk/en/news/7689a--shun-hing-group-cybersecurity-incident-notice))
- 경찰에 신고하고 개인정보보호공서(PCPD)에 알렸습니다. [공식] ([Shun Hing Group, Shun Hing Group Cybersecurity Incident Notice (2026.4.16)](https://www.panasonic.hk/en/news/7689a--shun-hing-group-cybersecurity-incident-notice))
- LockBit 랜섬웨어 그룹의 피해 주장 목록에 올랐습니다. [주장] ([Comparitech, Ransomware roundup: April 2026 (2026.4 정리)](https://comparitech.com/news/ransomware-roundup-april-2026))
- 침투 방법·취약점 종류는 미공개.
- 찾아본 곳: 회사 공지(panasonic.hk), Comparitech 4월 랜섬웨어 정리.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 고객 DB에 닿는 외부 경로와 관리자 계정 권한부터 점검합니다.
- **피해 줄이기:** 고객 연락처를 업무 시스템과 분리해 저장하고 대량 조회를 탐지합니다.

## 참고 자료

- Shun Hing Group, Shun Hing Group Cybersecurity Incident Notice (2026.4.16): https://www.panasonic.hk/en/news/7689a--shun-hing-group-cybersecurity-incident-notice
- Comparitech, Ransomware roundup: April 2026 (2026.4 정리): https://comparitech.com/news/ransomware-roundup-april-2026

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
