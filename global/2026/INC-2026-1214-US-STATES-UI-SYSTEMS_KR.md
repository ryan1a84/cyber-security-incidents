# [사고 기록] 미국 주 정부 실업수당·결제 시스템 연쇄 공격 (미국)

> 한 줄 요약: 10여 개 주 실업수당 시스템 중단, SSA 연결 차단. AI 도구 활용 추정 공격, 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1214-US-STATES-UI-SYSTEMS |
| 대상 | 미국 주 정부 실업수당·결제 시스템 연쇄 공격 (미국) |
| 구분 | 해외 |
| 발생일 | 12.4~ |
| 공개일 | 12.14 |
| 유형 | 서비스 중단 |
| 피해 | 10여 개 주 실업수당 시스템 중단, SSA 연결 차단 |
| 원인 | AI 도구 활용 추정 공격, 경로 미공개 |
| 피해 규모 | 큼 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [공식·보도] |
| 기록 기준일 | 2026-12-27 |

## 1. 사건 개요

- 12월 4일부터 미국 10여 개 주 정부 시스템이 공격받아 캔자스·메릴랜드·미주리·텍사스 실업수당 시스템이 멈췄습니다 [보도].
- 사회보장청(SSA)이 주 실업보험 시스템과의 연결을 예방 차원에서 끊었고, 메릴랜드주는 비상사태를 선포했습니다 [공식].
- 후속(12.23): 캔자스주는 12월 21일 재난 비상사태를 선포하고, 2018.7~2026.12.9 실업수당 청구자의 개인정보가 유출됐다고 확인했습니다. 메릴랜드·미주리에 이어 세 번째 비상 선포입니다 [보도].

## 2. 공격 기법

- 12월 4일 이후 여러 주 정부 시스템이 공격받았고, 일부 주의 지급 업무와 건강보험 거래소도 영향을 받았습니다. [보도] ([SecurityWeek, Social Security Administration Cuts Off Some Computer Connections From States Amid Cyberattacks (2026.12)](https://www.securityweek.com/social-security-administration-cuts-off-some-computer-connections-from-states-amid-cyberattacks/))
- SSA는 '사고가 발생 지점 밖으로 번지지 않도록' 주 실업보험 시스템과의 연결을 임시로 끊었다고 밝혔습니다. [공식] ([SecurityWeek, Social Security Administration Cuts Off Some Computer Connections From States Amid Cyberattacks (2026.12)](https://www.securityweek.com/social-security-administration-cuts-off-some-computer-connections-from-states-amid-cyberattacks/))
- 전문가들은 공격자가 AI 도구로 속도와 범위를 키웠다고 보고 있습니다. [추정] ([SecurityWeek, Social Security Administration Cuts Off Some Computer Connections From States Amid Cyberattacks (2026.12)](https://www.securityweek.com/social-security-administration-cuts-off-some-computer-connections-from-states-amid-cyberattacks/))
- 침투 방법·취약점 종류는 미공개입니다. 기사는 NemesIIS 악용 기사를 함께 걸었지만 관련성은 설명하지 않았습니다. 찾아본 곳: SecurityWeek(AP). [보도] ([SecurityWeek, Social Security Administration Cuts Off Some Computer Connections From States Amid Cyberattacks (2026.12)](https://www.securityweek.com/social-security-administration-cuts-off-some-computer-connections-from-states-amid-cyberattacks/))

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 외부 노출 주 정부 웹 서비스의 패치 상태와 웹셸 흔적부터 점검합니다.
- **기관 간 연동:** 연방·주 시스템 연동 구간을 끊어도 핵심 업무(신규 청구 확인)가 이어지게 대체 절차를 마련합니다.

## 참고 자료

- SecurityWeek, Social Security Administration Cuts Off Some Computer Connections From States Amid Cyberattacks (2026.12.14): https://www.securityweek.com/social-security-administration-cuts-off-some-computer-connections-from-states-amid-cyberattacks/
- The Record, City of Omaha confirms ransomware attack as states declare cyber emergencies (2026.12.23): https://therecord.media/omaha-cyberattack-ransomware-nebraska

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
