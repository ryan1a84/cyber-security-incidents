# [사고 기록] 체코 여러 도시 (시 경찰·주차 관리 시스템 공급업체 경유, 체코)

> 한 줄 요약: 도시 10곳 중 5곳 공격, 웹 서버·주차 시스템 중단. 같은 업체 시스템의 미패치 Microsoft 취약점 악용.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1222-CZECH-MUNICIPAL-PARKING-VENDOR |
| 대상 | 체코 여러 도시 (시 경찰·주차 관리 시스템 공급업체 경유, 체코) |
| 구분 | 해외 |
| 발생일 | 12월 중순 |
| 공개일 | 12.22 |
| 유형 | 서비스 중단 |
| 피해 | 도시 10곳 중 5곳 공격, 웹 서버·주차 시스템 중단 |
| 원인 | 같은 업체 시스템의 미패치 Microsoft 취약점 악용 |
| 피해 규모 | 중간 |
| 공격 비용 | 낮음(추정) |
| 최초 침투 경로 (공격자 관점) | 웹·API 직접 공략 (추정) |
| 무너진 통제 (실무 관점) | 패치 |
| ATT&CK 초기 침투 | T1190 Exploit Public-Facing Application (추정 매핑) |
| 근거 | [보도] |
| 기록 기준일 | 2026-12-27 |

## 1. 사건 개요

- 체코의 여러 도시가 연이은 공격을 받아 웹 서버를 내렸습니다. 주차 시스템 등 시 서비스가 멈췄고 도시 이름은 공개되지 않았습니다. [보도]
- 시 경찰·주차 관리 소프트웨어를 공급하는 업체의 고객 도시 10곳 중 5곳이 공격받았습니다. 업체는 일부 서버의 개인정보와 기술 데이터가 유출됐을 수 있다고 밝혔습니다. [보도]
- 국가사이버정보보안청(NÚKIB)과 협의해 서버를 조치했습니다. NÚKIB은 패치를 앞당기고 외부 노출을 줄이라고 권고했습니다. [보도]

## 2. 공격 기법

- 공격자는 Microsoft 소프트웨어 취약점을 노렸습니다. [보도] ([Anadolu Agency, Cyberattacks disrupt municipal services in several Czech towns (2026.12)](https://aa.com.tr/en/europe/cyberattacks-disrupt-municipal-services-in-several-czech-towns/4167235))
- 패치되지 않은 결함이라고만 보도됐고 CVE 번호는 공개되지 않았습니다. [보도] ([NationPress, Cyberattacks knock Czech city servers offline (2026.12)](https://www.nationpress.com/all/cyberattacks-knock-czech-city-servers-offline))
- 찾아본 곳: Anadolu Agency, NationPress. Radio Prague International 원문은 열지 못함.

## 3. 재발 방지 점검 포인트

- **공급업체 패치 책임:** 시청에 설치된 업체 서버의 Microsoft 패치를 누가 언제까지 하는지 계약에 적고, 긴급 패치는 기한을 따로 둡니다.
- **외부 노출 축소:** 주차·단속 시스템의 웹 서버는 필요한 화면만 외부에 열고 나머지는 VPN 뒤에 둡니다.
- **고객사 동시 점검:** 한 도시에서 공격이 확인되면 같은 제품을 쓰는 다른 도시도 바로 차단하고 점검합니다.

## 참고 자료

- Anadolu Agency, Cyberattacks disrupt municipal services in several Czech towns (2026.12.22): https://aa.com.tr/en/europe/cyberattacks-disrupt-municipal-services-in-several-czech-towns/4167235
- NationPress, Cyberattacks knock Czech city servers offline (2026.12.23): https://www.nationpress.com/all/cyberattacks-knock-czech-city-servers-offline

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
