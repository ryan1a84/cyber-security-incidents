# [사고 기록] Infoblox (네트워크 보안, 미국)

> 한 줄 요약: 회사 정보 일부, 고객 민감정보 반출(보도). SharePoint 데이터 이전 위탁 업체 침해 경유.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1116-INFOBLOX |
| 대상 | Infoblox (네트워크 보안, 미국) |
| 구분 | 해외 |
| 발생일 | 미공개 |
| 공개일 | 11.16 |
| 유형 | 정보 유출 |
| 피해 | 회사 정보 일부, 고객 민감정보 반출(보도) |
| 원인 | SharePoint 데이터 이전 위탁 업체 침해 경유 |
| 피해 규모 | 작음 |
| 공격 비용 | 중간 |
| 최초 침투 경로 (공격자 관점) | 협력사·클라우드 경유 |
| 무너진 통제 (실무 관점) | 협력사·클라우드 접근 |
| ATT&CK 초기 침투 | T1199 Trusted Relationship (추정 매핑) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 네트워크·보안 업체 Infoblox가 침해된 제3자 데이터 이전 업체를 거쳐 회사 정보 일부가 무단 접근됐다고 확인했습니다 [공식].
- 소식통은 고객 민감정보도 빠져나갔다고 했고, 영향 고객 수는 밝히지 않았습니다 [보도].

## 2. 공격 기법

- 회사는 침해된 제3자 데이터 이전 업체를 통해 접근이 이뤄졌다고 밝혔습니다. [공식] ([TechCrunch, Cyber giant Infoblox confirms security incident after hackers access 'company information' (2026.11)](https://techcrunch.com/2026/11/16/cyber-giant-infoblox-confirms-security-incident-after-hackers-access-company-information/))
- 소식통 두 명은 이 업체가 SharePoint 데이터 이전을 맡았다고 전했습니다. [보도] ([TechCrunch, Cyber giant Infoblox confirms security incident after hackers access 'company information' (2026.11)](https://techcrunch.com/2026/11/16/cyber-giant-infoblox-confirms-security-incident-after-hackers-access-company-information/))
- 제품·클라우드 서비스·업데이트·빌드 과정은 영향이 없다고 했습니다. [공식] ([TechCrunch, Cyber giant Infoblox confirms security incident after hackers access 'company information' (2026.11)](https://techcrunch.com/2026/11/16/cyber-giant-infoblox-confirms-security-incident-after-hackers-access-company-information/))

## 3. 재발 방지 점검 포인트

- **이전 작업 권한:** 데이터 이전 업체 계정은 작업 기간·범위만 열고 끝나면 바로 회수합니다.
- **외부 계정 감시:** 위탁 업체 계정의 대량 다운로드를 경보로 올립니다.

## 참고 자료

- TechCrunch, Cyber giant Infoblox confirms security incident after hackers access 'company information' (2026.11.16): https://techcrunch.com/2026/11/16/cyber-giant-infoblox-confirms-security-incident-after-hackers-access-company-information/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
