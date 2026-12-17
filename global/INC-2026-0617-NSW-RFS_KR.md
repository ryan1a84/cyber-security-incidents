# [사고 기록] 뉴사우스웨일스주 산불청 NSW RFS (호주)

> 한 줄 요약: 탈취 계정으로 원격 접속 시스템 침투, 일부 파일 반출. Nova 랜섬웨어 조직이 200GB 주장.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0617-NSW-RFS |
| 대상 | 뉴사우스웨일스주 산불청 NSW RFS (호주) |
| 구분 | 해외 |
| 발생일 |  |
| 공개일 | 6.17 |
| 유형 | 정보 유출 |
| 피해 | 내부 파일 일부 반출, 운영 비밀번호 재설정 |
| 원인 | 탈취 계정으로 원격 접속 시스템 로그인 |
| 피해 규모 | 작음 |
| 공격 비용 | 중간 |
| 최초 침투 경로 (공격자 관점) | 계정·키 사용 |
| 무너진 통제 (실무 관점) | 계정·키·세션 |
| ATT&CK 초기 침투 | T1078 Valid Accounts (추정 매핑) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 러시아어권 랜섬웨어 조직 Nova가 6월 중순 NSW 정부망 데이터 200GB를 가져갔다고 주장했고, 6월 17일 주 정부가 대응에 나섰습니다 [보도].
- 처음엔 "민감 정보 접근 증거 없음"이라고 했다가, 6월 29일 산불청이 무단 접근을 공식 확인하고 대원들에게 알렸습니다 [공식].
- 암호화는 못 했지만 일부 파일은 반출된 것으로 보이고, 산불 진화 업무 영향은 없다고 했습니다 [보도].

## 2. 공격 기법

- 산불청은 "사고가 탈취된 계정에서 시작됐고 원격 접속 시스템이 관련됐다"고 밝혔습니다. [공식] ([Information Age, NSW Rural Fire Service admits security incident (2026.6)](https://ia.acs.org.au/article/2026/nsw-rural-fire-service-admits-security-incident.html))
- 공격자는 원격 접속 솔루션 Citrix를 통해 데이터를 훔쳤다고 주장했습니다. [주장] ([Information Age, NSW Rural Fire Service admits security incident (2026.6)](https://ia.acs.org.au/article/2026/nsw-rural-fire-service-admits-security-incident.html))
- 무선·통신 인프라를 지원하는 외부 업체가 관련됐을 수 있다고 보도됐습니다. [보도] ([Information Age, NSW Rural Fire Service admits security incident (2026.6)](https://ia.acs.org.au/article/2026/nsw-rural-fire-service-admits-security-incident.html))
- 사고 뒤 기상청 서비스 계정 등 운영 비밀번호를 바꾸고 일부 웹사이트 접근을 막았습니다. [보도] ([Information Age, NSW Rural Fire Service admits security incident (2026.6)](https://ia.acs.org.au/article/2026/nsw-rural-fire-service-admits-security-incident.html))

## 3. 재발 방지 점검 포인트

- **원격 접속 계정:** Citrix 등 원격 접속은 전 계정에 피싱 방지형 2단계 인증을 걸고, 외부 업체 계정은 필요할 때만 엽니다.
- **이상 로그인 탐지:** 원격 접속 게이트웨이에서 새 기기·새 국가·비업무 시간 로그인을 경보로 겁니다.
- **공개 대응:** 공격자 주장 직후 "민감 정보 없음"이라고 단정하지 않고 확인된 범위만 알립니다.

## 참고 자료

- Information Age, NSW Rural Fire Service admits security incident (2026.6.29): https://ia.acs.org.au/article/2026/nsw-rural-fire-service-admits-security-incident.html

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
