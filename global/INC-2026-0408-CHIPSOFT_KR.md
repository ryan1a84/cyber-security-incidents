# [사고 기록] ChipSoft (의료 SW 공급사, 네덜란드)

> 한 줄 요약: 병원 70%가 쓰는 의료 SW 공급사 랜섬웨어. 클라우드 고객 환자 정보 탈취, 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0408-CHIPSOFT |
| 대상 | ChipSoft (의료 SW 공급사, 네덜란드) |
| 구분 | 해외 |
| 발생일 | 4.7 |
| 공개일 | 4.8 |
| 유형 | 랜섬웨어 |
| 피해 | 병원·의원 연동 중단, 클라우드 고객 환자 정보 탈취 |
| 원인 | 랜섬웨어, 침투 경로 미공개 |
| 피해 규모 | 큼 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 네덜란드 병원 약 70%가 쓰는 전자의무기록(HiX) 공급사 ChipSoft가 랜섬웨어에 당해 병원들이 연동을 끊었고, 클라우드형 HiX 365 고객의 환자 진료 정보가 탈취됐습니다 [공식·보도]. 중요 진료가 멈추지는 않았다고 의료 보안센터 Z-CERT가 밝혔습니다 [보도].

## 2. 공격 기법

- Z-CERT는 4월 7일 의료기관에 피해를 알리며 ChipSoft와의 VPN 연결을 끊고 트래픽을 감시하라고 권고했습니다. [보도] ([NL Times, Ransomware attack on company that manages Dutch hospitals' patient files (2026.4.8)](https://nltimes.nl/2026/04/08/ransomware-attack-company-manages-dutch-hospitals-patient-files))
- ChipSoft는 Zorgportaal·HiX Mobile·Zorgplatform 연결을 끊고 단계적 복구와 새 로그인 정보 발급에 들어갔습니다. [공식] ([The Record, Dutch hospitals face disruptions after ransomware attack on software provider ChipSoft (2026.4.9)](https://therecord.media/chipsoft-ransomware-attack-disrupts-dutch-hospitals))
- 11개 병원이 ChipSoft 소프트웨어 연결을 일시적으로 끊었습니다. [보도] ([The Record, Dutch hospitals face disruptions after ransomware attack on software provider ChipSoft (2026.4.9)](https://therecord.media/chipsoft-ransomware-attack-disrupts-dutch-hospitals))
- 이후 클라우드형 HiX 365를 쓰는 일반의·재활기관·로테르담 안과병원의 환자 진료 정보가 탈취됐다고 확인했고, 감독기관에 66건의 침해 신고가 들어왔습니다. [공식] ([DutchNews, Patient medical data stolen in Chipsoft ransomware attack (2026.4.17)](https://www.dutchnews.nl/2026/04/patient-medical-data-stolen-in-chipsoft-ransomware-attack/))
- 침투 방법·취약점 종류는 미공개
- 찾아본 곳: NL Times, The Record, DutchNews 보도

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 의료 SW 공급사의 원격 지원 VPN·관리 계정 경로부터 점검합니다.
- **고객 연동 분리:** 공급사 침해 때 바로 끊을 수 있게 VPN·연동 계정을 고객사별로 나누고 목록을 유지합니다.

## 참고 자료

- NL Times, Ransomware attack on company that manages Dutch hospitals' patient files (2026.4.8): https://nltimes.nl/2026/04/08/ransomware-attack-company-manages-dutch-hospitals-patient-files
- The Record, Dutch hospitals face disruptions after ransomware attack on software provider ChipSoft (2026.4.9): https://therecord.media/chipsoft-ransomware-attack-disrupts-dutch-hospitals
- DutchNews, Patient medical data stolen in Chipsoft ransomware attack (2026.4.17): https://www.dutchnews.nl/2026/04/patient-medical-data-stolen-in-chipsoft-ransomware-attack/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
