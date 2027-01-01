# [사고 기록] Crédit Mutuel Arkéa (프랑스)

> 한 줄 요약: 그룹 자기 계좌에서 약 1억 유로 이상 이체(보도). 제3자 서비스 업체 플랫폼을 거쳐 그룹 자체 계좌 접근.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1104-CM-ARKEA |
| 대상 | Crédit Mutuel Arkéa (프랑스) |
| 구분 | 해외 |
| 발생일 | 11월 초 (며칠간) |
| 공개일 | 11.4 |
| 유형 | 금전 탈취 |
| 피해 | 그룹 자기 계좌에서 약 1억 유로 이상 이체(보도) |
| 원인 | 제3자 서비스 업체 플랫폼을 거쳐 그룹 자체 계좌 접근 |
| 피해 규모 | 큼 |
| 공격 비용 | 중간 |
| 최초 침투 경로 (공격자 관점) | 협력사·클라우드 경유 |
| 무너진 통제 (실무 관점) | 협력사·클라우드 접근 |
| ATT&CK 초기 침투 | T1199 Trusted Relationship (추정 매핑) |
| 근거 | [공식·보도] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 프랑스 은행 그룹 Crédit Mutuel Arkéa가 제3자 업체 플랫폼을 거친 공격으로 그룹 자체 계좌에서 돈이 빠져나갔다고 밝혔습니다 [공식].
- 금액은 공식 발표가 없고, 1억 유로 이상(Le Télégramme 약 1.18억 유로) 보도에 회사는 규모는 맞다고 했습니다 [보도]. 고객 계좌는 영향이 없습니다.

## 2. 공격 기법

- 공격자는 제3자 서비스 업체 플랫폼을 이용해 고객 계좌가 아닌 그룹 자체 계좌에 접근했습니다. [공식] ([Clubic, Cyberattaque au Crédit Mutuel Arkéa : plus de 100 millions d'euros détournés via un prestataire (2026.11)](https://www.clubic.com/actualite-637615-fortuneo-victime-d-une-fraude-les-clients-a-l-abri-mais-des-millions-d-euros-auraient-ete-detournes.html))
- 조사가 ZachXBT에 따르면 자금은 며칠에 걸쳐 여러 암호화폐 거래소 계정에서 스테이블코인으로 빠져나갔습니다. [보도] ([Clubic, Cyberattaque au Crédit Mutuel Arkéa : plus de 100 millions d'euros détournés via un prestataire (2026.11)](https://www.clubic.com/actualite-637615-fortuneo-victime-d-une-fraude-les-clients-a-l-abri-mais-des-millions-d-euros-auraient-ete-detournes.html))
- 일부 매체는 온라인 은행 Fortuneo를 진입점으로 지목했지만 Arkéa는 부인했습니다. [보도] ([Clubic, Cyberattaque au Crédit Mutuel Arkéa : plus de 100 millions d'euros détournés via un prestataire (2026.11)](https://www.clubic.com/actualite-637615-fortuneo-victime-d-une-fraude-les-clients-a-l-abri-mais-des-millions-d-euros-auraient-ete-detournes.html))

## 3. 재발 방지 점검 포인트

- **업체 연동 이체:** 외부 업체 플랫폼에서 시작된 자기 계좌 이체에 금액 한도와 이중 승인을 겁니다.
- **이상 이체 탐지:** 며칠에 걸친 반복 이체와 암호화폐 거래소 앞 송금을 실시간으로 잡습니다.

## 참고 자료

- Clubic, Cyberattaque au Crédit Mutuel Arkéa : plus de 100 millions d'euros détournés via un prestataire (2026.11.4): https://www.clubic.com/actualite-637615-fortuneo-victime-d-une-fraude-les-clients-a-l-abri-mais-des-millions-d-euros-auraient-ete-detournes.html

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
