# [사고 기록] 스페인 교통총국 DGT (스페인)

> 한 줄 요약: miDGT 앱·전자 민원 제한, 자료 유출은 미확인. 사이버 공격, 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1221-SPAIN-DGT |
| 대상 | 스페인 교통총국 DGT (스페인) |
| 구분 | 해외 |
| 발생일 | 미공개 |
| 공개일 | 12.21 |
| 유형 | 서비스 중단 |
| 피해 | miDGT 앱·전자 민원 제한, 자료 유출은 미확인 |
| 원인 | 사이버 공격, 경로 미공개 |
| 피해 규모 | 큼 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [공식·보도] |
| 기록 기준일 | 2026-12-27 |

## 1. 사건 개요

- 운전면허·차량 등록을 맡는 DGT가 12.21 사이버 보안 사고를 알리고 일부 서비스가 며칠간 제한된다고 밝혔습니다. [공식]
- miDGT 앱과 전자 민원 창구가 제한됐고, 국가암호센터(CCN)와 함께 안전을 확인하며 단계적으로 복구합니다. [보도]
- EFE는 소식통을 인용해 12.6 침입해 신고 DB에서 100개 넘는 파일을 가져갔다고 보도했지만, DGT는 유출을 확인하지 않았습니다. [보도]

## 2. 공격 기법

- 소식통은 웹사이트 채팅 상담 기능의 결함이 쓰였다고 했으나 DGT가 확인하지 않은 내용입니다. [보도] ([Andalucía Información, Oleada de ciberataques: de la DGT a la Universidad de Córdoba (2026.12)](https://www.andaluciainformacion.es/espana/ciberataques-espana-dgt-hacienda-universidad-cordoba-ia/202612240921463574526.html))
- 침투 방법·취약점 종류는 미공개입니다. [보도] ([스페인 내무부, DGT 공지 (2026.12)](https://www.interior.gob.es/opencms/es/detalle/articulo/Comunicado-de-la-Direccion-General-de-Trafico-DGT-./))
- 찾아본 곳: 내무부 공지, Andalucía Información.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 경로가 나오기 전까지 외부에 열린 관리 화면과 원격접속을 줄이고, 망 분리 차단 절차를 점검합니다.
- **대체 창구:** 온라인 서비스가 멈췄을 때 쓸 임시 신청·결제 창구와 기한 연장 기준을 미리 정합니다.
- **웹 부가 기능 격리:** 채팅 상담 같은 부가 기능은 본 업무 DB와 분리된 구간에서 돌립니다. (추정 경로 기준)

## 참고 자료

- 스페인 내무부, DGT 공지 (2026.12.21): https://www.interior.gob.es/opencms/es/detalle/articulo/Comunicado-de-la-Direccion-General-de-Trafico-DGT-./
- Andalucía Información, Oleada de ciberataques: de la DGT a la Universidad de Córdoba (2026.12.24): https://www.andaluciainformacion.es/espana/ciberataques-espana-dgt-hacienda-universidad-cordoba-ia/202612240921463574526.html

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
