# [사고 기록] 유럽 정부기관 Ivanti EPMM 침해 (네덜란드·EU·핀란드)

> 한 줄 요약: 정부기관 직원 이름·업무 연락처, 최대 5만 명. Ivanti EPMM 제로데이(CVE-2026-1281 등) 악용.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0206-EU-GOV-IVANTI-EPMM |
| 대상 | 유럽 정부기관 Ivanti EPMM 침해 (네덜란드·EU·핀란드) |
| 구분 | 해외 |
| 발생일 | 미상 |
| 공개일 | 2.6 |
| 유형 | 취약점 악용 |
| 피해 | 정부기관 직원 이름·업무 연락처, 최대 5만 명 |
| 원인 | Ivanti EPMM 제로데이(CVE-2026-1281 등) 악용 |
| 피해 규모 | 중간 |
| 공격 비용 | 높음 |
| 최초 침투 경로 (공격자 관점) | 웹·API 직접 공략 |
| 무너진 통제 (실무 관점) | 패치 |
| ATT&CK 초기 침투 | T1190 Exploit Public-Facing Application (추정) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-30 |

## 1. 사건 개요

- 모바일 단말 관리(MDM) 솔루션 Ivanti EPMM의 제로데이가 악용돼 네덜란드 개인정보보호청(AP)·사법위원회, EU 집행위원회, 핀란드 정부 IT센터 Valtori가 잇따라 침해를 공개했습니다 [공식]. 직원 이름·업무 연락처가 나갔고 Valtori는 최대 5만 명 규모입니다 [보도].

## 2. 공격 기법

- CVE-2026-1281·CVE-2026-1340은 인증 없이 원격 코드 실행이 되는 CVSS 9.8 취약점으로, 1월 29일 패치 전 제로데이로 악용됐습니다. [보도] ([The Hacker News, Dutch Authorities Confirm Ivanti Zero-Day Exploit (2026.2)](https://thehackernews.com/2026/02/dutch-authorities-confirm-ivanti-zero.html))
- 공개 시점에 제로데이로 악용이 확인된 것은 CVE-2026-1281입니다. CVE-2026-1340은 당시 악용 여부가 불분명했고, CISA는 4월 8일에야 KEV에 올렸습니다. [보도] ([Rapid7, Critical Ivanti EPMM zero-day exploited in the wild (2026.1.30)](https://rapid7.com/blog/post/etr-critical-ivanti-endpoint-manager-mobile-epmm-zero-day-exploited-in-the-wild-eitw-cve-2026-1281-1340), [Cybersecurity Dive, CISA adds second critical flaw in Ivanti EPMM to KEV (2026.4)](https://cybersecuritydive.com/news/cisa-second-critical-flaw-ivanti-epmm-exploited/817080))
- 네덜란드 AP와 사법위원회는 2월 6일 의회 보고로 피해를 확인했고, 직원 이름·업무 이메일·전화번호가 노출됐습니다. [공식] ([The Hacker News, Dutch Authorities Confirm Ivanti Zero-Day Exploit (2026.2)](https://thehackernews.com/2026/02/dutch-authorities-confirm-ivanti-zero.html))
- EU 집행위원회는 중앙 MDM에서 공격 흔적을 찾아 9시간 안에 차단했고 단말 감염은 없다고 밝혔습니다. [공식] ([The Hacker News, Dutch Authorities Confirm Ivanti Zero-Day Exploit (2026.2)](https://thehackernews.com/2026/02/dutch-authorities-confirm-ivanti-zero.html))
- Valtori는 1월 30일 침해를 확인했으며, 지운 데이터를 '삭제 표시'만 하고 실제로는 남겨 둬 그동안 서비스를 쓴 모든 기관 정보가 노출됐을 수 있다고 했습니다. [보도] ([The Hacker News, Dutch Authorities Confirm Ivanti Zero-Day Exploit (2026.2)](https://thehackernews.com/2026/02/dutch-authorities-confirm-ivanti-zero.html))
- 특정 트리거로만 깨어나는 휴면 페이로드를 심은 사례도 있어, 초기 접근 중개(IAB) 수법과 닮았다는 분석이 나왔습니다. [보도] ([The Hacker News, Dutch Authorities Confirm Ivanti Zero-Day Exploit (2026.2)](https://thehackernews.com/2026/02/dutch-authorities-confirm-ivanti-zero.html))

## 3. 재발 방지 점검 포인트

- **MDM 서버:** MDM 같은 관리 서버는 인터넷 노출을 끊거나 접속 IP를 제한하고, 긴급 패치는 당일 적용합니다.
- **사후 점검:** 패치 뒤에도 웹셸·휴면 페이로드를 찾는 침해 흔적 점검을 따로 돌립니다.
- **피해 줄이기:** 지운 데이터가 실제로 지워지는지 확인하고, MDM에 쌓이는 개인정보 보관 기간을 줄입니다.

## 참고 자료

- The Hacker News, Dutch Authorities Confirm Ivanti Zero-Day Exploit (2026.2): https://thehackernews.com/2026/02/dutch-authorities-confirm-ivanti-zero.html
- Rapid7, Critical Ivanti EPMM zero-day exploited in the wild (2026.1.30): https://rapid7.com/blog/post/etr-critical-ivanti-endpoint-manager-mobile-epmm-zero-day-exploited-in-the-wild-eitw-cve-2026-1281-1340
- Cybersecurity Dive, CISA adds second critical flaw in Ivanti EPMM to KEV (2026.4): https://cybersecuritydive.com/news/cisa-second-critical-flaw-ivanti-epmm-exploited/817080

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
