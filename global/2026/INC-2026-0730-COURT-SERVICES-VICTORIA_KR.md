# [사고 기록] 빅토리아주 법원행정처 (Court Services Victoria, 호주)

> 한 줄 요약: 치안·소년법원 온라인 심리 연결 정보 유출. 참여자 이메일·역할, 해커 "2019"가 2.8만 줄 공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0730-COURT-SERVICES-VICTORIA |
| 대상 | 빅토리아주 법원행정처 (Court Services Victoria, 호주) |
| 구분 | 해외 |
| 발생일 | - |
| 공개일 | 7.30 |
| 유형 | 정보 유출 |
| 피해 | 온라인 심리 참여자 이메일·역할 유출 |
| 원인 | 온라인 심리 연결 시스템 무단 접근, 경로 미공개 |
| 피해 규모 | 작음 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 호주 빅토리아주 법원행정처(CSV)가 치안법원·소년법원 관련 데이터 보안 사고에 대응 중이라고 확인했습니다 [공식].
- 해커 "2019"가 7월 15일 포럼에 2만 8,600줄이 넘는 법원 기록을 가졌다고 올렸고, 일부를 무료로 풀었습니다 [주장].

## 2. 공격 기법

- 유출된 것은 2022~2026년 지방 법원들의 온라인 심리에 참여자를 연결하는 데 쓰인 정보입니다. [공식] ([Cyber Daily, Court Services Victoria courts data breach following hacker claims (2026.07)](https://www.cyberdaily.au/security/13979-exclusive-court-services-victoria-courts-data-breach-following-hacker-claims))
- 공개 정보(사건명·심리 일시·참여자 이름) 외에 이메일 주소와 사건 내 역할(변호인·직원·방청인 등)이 새어 나갔습니다. [공식] ([Cyber Daily, Court Services Victoria courts data breach following hacker claims (2026.07)](https://www.cyberdaily.au/security/13979-exclusive-court-services-victoria-courts-data-breach-following-hacker-claims))
- 해당 시스템은 사건관리시스템(CMS)과 분리돼 있으며, CSV는 "정보에 접근한 경로를 막았다"고만 밝혔습니다. [공식] ([Cyber Daily, Court Services Victoria courts data breach following hacker claims (2026.07)](https://www.cyberdaily.au/security/13979-exclusive-court-services-victoria-courts-data-breach-following-hacker-claims))
- 해커 "2019"는 올해 호주 기관 여러 곳을 노렸다고 보도됐습니다. [주장] ([Cyber Daily, Court Services Victoria courts data breach following hacker claims (2026.07)](https://www.cyberdaily.au/security/13979-exclusive-court-services-victoria-courts-data-breach-following-hacker-claims))
- 찾아본 곳: Cyber Daily, BlackFog 7월 정리. 침투 방법·취약점 종류는 미공개.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 심리 일정·연결 정보를 다루는 보조 시스템도 본 시스템과 같은 접근 통제를 적용합니다.
- **데이터 보관:** 지난 심리의 연결 정보처럼 쓰임이 끝난 데이터는 정해진 기한 뒤 지웁니다.

## 참고 자료

- Cyber Daily, Court Services Victoria courts data breach following hacker claims (2026.7.30): https://www.cyberdaily.au/security/13979-exclusive-court-services-victoria-courts-data-breach-following-hacker-claims
- BlackFog, The State of Ransomware July 2026 (2026.8): https://www.blackfog.com/the-state-of-ransomware-july-2026/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
