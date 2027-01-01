# [사고 기록] 로열 푸즈 (Royal Foods, 호주)

> 한 줄 요약: 퀸즐랜드 식품 공급사 관리 업무 IT 일부 침해. The Gentlemen이 유출 사이트에 게시, 데이터 보유 정황.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0710-ROYAL-FOODS |
| 대상 | 로열 푸즈 (Royal Foods, 호주) |
| 구분 | 해외 |
| 발생일 | - |
| 공개일 | 7.10 |
| 유형 | 랜섬웨어 |
| 피해 | 관리 업무 IT 일부 침해, 데이터 보유 정황 |
| 원인 | 내부 IT 무단 접근(The Gentlemen 주장), 경로 미공개 |
| 피해 규모 | 작음 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 호주 퀸즐랜드의 식품 공급사 로열 푸즈가 사이버 보안 사고에 대응 중이라고 확인했습니다 [공식].
- 랜섬웨어 그룹 The Gentlemen이 7월 7일 유출 사이트에 회사를 올리고 6일이 안 되는 공개 시한을 걸었습니다 [주장].

## 2. 공격 기법

- "권한 없는 제3자가 관리 업무와 관련된 내부 IT 환경 일부에 접근했다"고 밝혔습니다. [공식] ([Cyber Daily, Royal Foods confirms cyber incident following The Gentlemen ransomware claims (2026.07)](https://www.cyberdaily.au/security/13888-hacked-royal-foods-confirms-cyber-incident-following-the-gentlemen-ransomware-claims))
- 공격자가 "회사 관련 데이터 일부를 가진" 정황을 확인했고, 개인정보가 포함되면 당사자에게 알리겠다고 했습니다. [공식] ([Cyber Daily, Royal Foods confirms cyber incident following The Gentlemen ransomware claims (2026.07)](https://www.cyberdaily.au/security/13888-hacked-royal-foods-confirms-cyber-incident-following-the-gentlemen-ransomware-claims))
- The Gentlemen은 피해 기관 수로 Qilin 다음가는 서비스형 랜섬웨어(RaaS)이고, 최근 호주 피해 기관은 Mackay Sugar였습니다. [보도] ([Cyber Daily, Royal Foods confirms cyber incident following The Gentlemen ransomware claims (2026.07)](https://www.cyberdaily.au/security/13888-hacked-royal-foods-confirms-cyber-incident-following-the-gentlemen-ransomware-claims))
- 찾아본 곳: Cyber Daily, BlackFog 7월 정리. 침투 방법·취약점 종류는 미공개.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 외부 노출 원격 접속과 관리자 계정 다중 인증부터 확인합니다.
- **업무망 분리:** 관리 업무 시스템이 뚫려도 생산·물류 시스템으로 번지지 않게 망을 나눕니다.

## 참고 자료

- Cyber Daily, Royal Foods confirms cyber incident following The Gentlemen ransomware claims (2026.7.10): https://www.cyberdaily.au/security/13888-hacked-royal-foods-confirms-cyber-incident-following-the-gentlemen-ransomware-claims
- BlackFog, The State of Ransomware July 2026 (2026.8): https://www.blackfog.com/the-state-of-ransomware-july-2026/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
