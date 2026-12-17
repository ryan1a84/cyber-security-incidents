# [사고 기록] 니덱 차운충 테크놀로지 (니덱 대만 자회사, 대만)

> 한 줄 요약: 대만 자회사 서버 랜섬웨어, 서버·네트워크 차단. Blackfield가 200만 달러 요구.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0624-NIDEC-CHAUN-CHOUNG |
| 대상 | 니덱 차운충 테크놀로지 (니덱 대만 자회사, 대만) |
| 구분 | 해외 |
| 발생일 | 6.22 |
| 공개일 | 6.24 |
| 유형 | 랜섬웨어 |
| 피해 | 자회사 서버 암호화, 서버·네트워크 차단 |
| 원인 | 랜섬웨어 감염, 침투 경로 미공개 |
| 피해 규모 | 작음 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 일본 모터 업체 니덱의 대만 자회사 서버 일부가 랜섬웨어에 걸렸습니다 [공식].
- 니덱은 정보 유출 가능성을 밝혔지만 유출 확인은 없다고 했고, 생산·출하 영향은 조사 중이라고 했습니다 [공식].
- 니덱은 2024년 10월 베트남 법인도 랜섬웨어 피해를 봤습니다. 해외 자회사가 반복해서 뚫린 사례입니다 [보도].

## 2. 공격 기법

- 니덱은 6월 22일 니덱 차운충 테크놀로지 서버 일부에서 랜섬웨어 피해를 확인했다고 6월 24일 공지했습니다. [공식] ([BleepingComputer, Blackfield ransomware asks Nidec Corporation for $2 million ransom (2026.6)](https://www.bleepingcomputer.com/news/security/blackfield-ransomware-asks-nidec-corporation-for-2-million-ransom/))
- 해당 서버와 네트워크를 차단하는 긴급 조치를 했고, 다른 그룹사로 번지지 않을 것으로 봤습니다. [공식] ([BleepingComputer, Blackfield ransomware asks Nidec Corporation for $2 million ransom (2026.6)](https://www.bleepingcomputer.com/news/security/blackfield-ransomware-asks-nidec-corporation-for-2-million-ransom/))
- Blackfield 랜섬웨어 조직이 범행을 주장하며 데이터 삭제 대가로 200만 달러를 요구했고, BleepingComputer는 샘플을 검증하지 못했습니다. [주장] ([BleepingComputer, Blackfield ransomware asks Nidec Corporation for $2 million ransom (2026.6)](https://www.bleepingcomputer.com/news/security/blackfield-ransomware-asks-nidec-corporation-for-2-million-ransom/))
- 침투 방법·취약점 종류는 미공개.
- 찾아본 곳: 니덱 6.24 공지(BleepingComputer 인용), BleepingComputer.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 해외 자회사의 외부 노출 서버와 원격 접속 장비를 본사 기준으로 같이 점검합니다.
- **자회사 분리:** 자회사 네트워크에서 본사·다른 법인으로 가는 경로를 끊어 둘 수 있게 미리 나눠 둡니다.

## 참고 자료

- BleepingComputer, Blackfield ransomware asks Nidec Corporation for $2 million ransom (2026.6.30): https://www.bleepingcomputer.com/news/security/blackfield-ransomware-asks-nidec-corporation-for-2-million-ransom/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
