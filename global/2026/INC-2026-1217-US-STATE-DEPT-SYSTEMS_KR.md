# [사고 기록] 미국 국무부 (내부 시스템, 미국)

> 한 줄 요약: 일부 시스템 오프라인 전환, 유출 여부 미확인. NemesIIS 공개에 따른 대응, 실제 침해 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1217-US-STATE-DEPT-SYSTEMS |
| 대상 | 미국 국무부 (내부 시스템, 미국) |
| 구분 | 해외 |
| 발생일 | 12.17 |
| 공개일 | 12.17 |
| 유형 | 서비스 중단 |
| 피해 | 일부 시스템 오프라인 전환, 유출 여부 미확인 |
| 원인 | NemesIIS 공개에 따른 대응, 실제 침해 경로 미공개 |
| 피해 규모 | 중간 |
| 공격 비용 | 낮음(추정) |
| 최초 침투 경로 (공격자 관점) | 웹·API 직접 공략 (추정) |
| 무너진 통제 (실무 관점) | 패치 (추정) |
| ATT&CK 초기 침투 | T1190 Exploit Public-Facing Application (추정 매핑) |
| 근거 | [보도] |
| 기록 기준일 | 2026-12-27 |

## 1. 사건 개요

- 미국 국무부는 12월 17일 잠재적 보안 사고를 조사하면서 일부 시스템을 내렸습니다. 내부 문서를 본 Reuters에 따르면 사고대응팀이 조사하고 있습니다. [보도]
- 어떤 시스템인지와 민감정보 접근 여부는 밝히지 않았고, 대변인은 사이버 공격이라고 확정하지 않았습니다. [보도]
- 이달 초 파일 전송 시스템 SHIFTS가 침해돼 해외 거래처 지급이 막힌 사고와의 관계는 확인되지 않았습니다. [보도]

## 2. 공격 기법

- 대변인은 이번 조치가 Microsoft 소프트웨어의 NemesIIS 취약점 공개와 관련 있다고 설명했으나, 이 취약점으로 침해됐다고 확인하지는 않았습니다. [보도] ([Newsmax Wires(Yahoo News), State Dept Takes Systems Offline Over Suspected Cyber Breach (2026.12)](https://www.yahoo.com/news/us/articles/state-dept-takes-systems-offline-003723986.html))
- 침투 방법·취약점 종류는 미공개입니다. [보도] ([Newsmax Wires(Yahoo News), State Dept Takes Systems Offline Over Suspected Cyber Breach (2026.12)](https://www.yahoo.com/news/us/articles/state-dept-takes-systems-offline-003723986.html))
- 찾아본 곳: Newsmax Wires(Yahoo News).

## 3. 재발 방지 점검 포인트

- **NemesIIS 점검:** 인터넷에 열린 IIS 서버를 모두 확인해 패치하고 패치 전 접속 기록에서 침해 흔적을 찾습니다. (추정 경로 기준)
- **파일 전송 시스템 분리:** 외부 거래처와 파일을 주고받는 시스템은 내부망과 떨어진 구간에 둡니다.

## 참고 자료

- Newsmax Wires(Yahoo News), State Dept Takes Systems Offline Over Suspected Cyber Breach (2026.12.18): https://www.yahoo.com/news/us/articles/state-dept-takes-systems-offline-003723986.html

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
