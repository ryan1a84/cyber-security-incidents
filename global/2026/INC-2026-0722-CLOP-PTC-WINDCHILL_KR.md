# [사고 기록] PTC Windchill·FlexPLM 사용 기업 (Cl0p 추정, 여러 나라)

> 한 줄 요약: 제조업 PLM 서버 Windchill·FlexPLM의 무인증 RCE 취약점을 Cl0p 추정 조직이 대량 악용.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0722-CLOP-PTC-WINDCHILL |
| 대상 | PTC Windchill·FlexPLM 사용 기업 (Cl0p 추정, 여러 나라) |
| 구분 | 해외 |
| 발생일 | - |
| 공개일 | 7.22 |
| 유형 | 데이터 탈취 |
| 피해 | PLM 서버 대량 악용, 설계·제품 데이터 탈취 캠페인 |
| 원인 | 역직렬화 RCE(CVE-2026-12569) 미패치 서버 악용 |
| 피해 규모 | 중간 |
| 공격 비용 | 낮음(추정) |
| 최초 침투 경로 (공격자 관점) | 웹·API 직접 공략 |
| 무너진 통제 (실무 관점) | 패치 |
| ATT&CK 초기 침투 | T1190 Exploit Public-Facing Application (추정 매핑) |
| 근거 | [국외(보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- ReliaQuest가 PTC Windchill·FlexPLM의 무인증 원격 코드 실행 취약점(CVE-2026-12569, CVSS 9.3)이 실제 악용되고 있다고 보고했습니다 [보도].
- MOVEit·Cleo 때처럼 Cl0p으로 보이는 조직이 데이터 탈취 캠페인을 벌이는 것으로 분석됐습니다. 피해 조직 수와 나라는 공개되지 않았습니다.
- PTC는 6월 17일 패치, 6월 26일 위협 증가 경고를 냈고 CISA는 KEV에 올렸습니다. 독일 BSI는 고객사에 직접 연락했습니다.

## 2. 공격 기법

- CVE-2026-12569는 Windchill·FlexPLM의 안전하지 않은 역직렬화 취약점으로, 인증 없이 원격 코드를 실행합니다. [보도] ([CyberInsider, Cl0p ransomware launches new large-scale data theft campaign (2026.07)](https://cyberinsider.com/cl0p-ransomware-launches-new-large-scale-data-theft-campaign/))
- PTC는 6월 17일 패치를 냈고, 6월 26일 위협 활동 증가를 경고했습니다. [보도] ([CyberInsider, Cl0p ransomware launches new large-scale data theft campaign (2026.07)](https://cyberinsider.com/cl0p-ransomware-launches-new-large-scale-data-theft-campaign/))
- ReliaQuest는 7월 22일 실제 악용을 보고했고, 수법이 과거 Cl0p 캠페인과 매우 비슷하다고 봤습니다. [보도] ([CyberInsider, Cl0p ransomware launches new large-scale data theft campaign (2026.07)](https://cyberinsider.com/cl0p-ransomware-launches-new-large-scale-data-theft-campaign/))
- CM Alliance는 취약한 시스템을 노린 Cl0p 데이터 탈취 공격으로 정리했습니다. [보도] ([CM Alliance, Major Cyber Attacks, Data Breaches, Ransomware Attacks in July 2026 (2026.08)](https://www.cm-alliance.com/cybersecurity-blog/major-cyber-attacks-data-breaches-ransomware-attacks-in-july-2026))

## 3. 재발 방지 점검 포인트

- **PLM 서버:** Windchill·FlexPLM은 업데이트(CS473270)를 바로 적용하고, 인터넷에서 직접 닿지 않게 VPN 뒤로 옮깁니다.
- **침해 확인:** 패치 전 노출됐던 서버는 격리·증거 보존 후 웹셸과 대량 반출 흔적을 확인하고 운영에 돌립니다.

## 참고 자료

- CyberInsider, Cl0p 대규모 데이터 탈취 캠페인 (2026.7.24): https://cyberinsider.com/cl0p-ransomware-launches-new-large-scale-data-theft-campaign/
- CM Alliance, Major Cyber Attacks July 2026: https://www.cm-alliance.com/cybersecurity-blog/major-cyber-attacks-data-breaches-ransomware-attacks-in-july-2026

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
