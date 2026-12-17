# [사고 기록] 다우니스 컬렉터블스 (Downies, 호주)

> 한 줄 요약: 호주 주화·수집품 판매사 네트워크 이상 활동 확인. 랜섬웨어 그룹 Settra가 500GB 탈취 주장.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0723-DOWNIES-COLLECTABLES |
| 대상 | 다우니스 컬렉터블스 (Downies, 호주) |
| 구분 | 해외 |
| 발생일 | 7.6 |
| 공개일 | 7.23 |
| 유형 | 랜섬웨어 |
| 피해 | 네트워크 이상 활동, 500GB 탈취 주장 |
| 원인 | 네트워크 침입(Settra 주장), 경로 미공개 |
| 피해 규모 | 작음 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 호주 수집품 판매사 다우니스가 7월 6일 네트워크에서 의심 활동을 찾았고, 다크웹 유출 사이트 게시와 연관된 것으로 본다고 밝혔습니다 [공식].
- 포렌식 전문가와 조사 중이며 정부·수사기관에 알렸습니다. 어떤 데이터가 나갔는지는 아직 밝히지 않았습니다.

## 2. 공격 기법

- 회사는 7월 6일 네트워크 의심 활동을 확인했고, 유출 사이트 게시와 "연관됐다고 보지만 아직 확실하지 않다"고 했습니다. [공식] ([Cyber Daily, Downies Collectables investigating dark web claims (2026.07)](https://www.cyberdaily.au/security/13945-exclusive-downies-collectables-investigating-darkweb-claims))
- Settra가 7월 21일 유출 사이트에 다우니스를 올리고 재무 정보·직원 급여 자료 등 500GB 넘게 빼냈다고 주장했습니다. [주장] ([Cyber Daily, Downies Collectables investigating dark web claims (2026.07)](https://www.cyberdaily.au/security/13945-exclusive-downies-collectables-investigating-darkweb-claims))
- Settra는 2026년 6월부터 활동했고 피해 기관 26곳을 올렸으며 대부분 미국·영국입니다. [보도] ([Cyber Daily, Downies Collectables investigating dark web claims (2026.07)](https://www.cyberdaily.au/security/13945-exclusive-downies-collectables-investigating-darkweb-claims))
- 찾아본 곳: Cyber Daily, BlackFog 7월 정리. 침투 방법·취약점 종류는 미공개.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 외부 노출 원격 접속과 관리자 계정 다중 인증부터 확인합니다.
- **반출 탐지:** 500GB급 외부 전송이 2주 넘게 모르고 지나가지 않도록 전송량 이상 알림을 둡니다.

## 참고 자료

- Cyber Daily, Downies Collectables investigating dark web claims (2026.7.23): https://www.cyberdaily.au/security/13945-exclusive-downies-collectables-investigating-darkweb-claims
- BlackFog, The State of Ransomware July 2026 (2026.8): https://www.blackfog.com/the-state-of-ransomware-july-2026/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
