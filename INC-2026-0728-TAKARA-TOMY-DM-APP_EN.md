# [Incident Record] Takara Tomy (타카라토미) (Duel Masters support app, Japan)

> Summary: Up to 155,000 people. A flaw in the app's authentication function let users view others' personal data; left open for about a year.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0728-TAKARA-TOMY-DM-APP |
| Target | Takara Tomy (Duel Masters support app, Japan) |
| Category | Overseas Game Company |
| Occurred | 2025.8.1 |
| Disclosed | 7.28 |
| Type | Information exposure |
| Damage | Personal data of up to 155,000 people viewable |
| Cause | Design/implementation flaw in the app's user authentication function |
| Impact Scale | Medium |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Overseas (Official)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Takara Tomy announced that the official support app for the TCG "Duel Masters" had a vulnerability that, under certain conditions, let a third party view other users' personal data [Official].
- It was open for about a year, from the app's launch on August 1, 2025 until the fix was completed on July 13, and affected up to about 155,000 people.
- No actual viewing or abuse was confirmed. Since the app held names, addresses, phone numbers, birthdays and even X accounts, it is a useful case of authorization checks in game community apps [Inferred].

## 2. Attack Techniques

- A flaw arose when the user authentication function was designed and implemented during development; under certain conditions a third party could view other users' data. [Official] ([Takara Tomy, Notice on possible viewing of personal data in the Duel Masters support app (2026.07)](https://www.takaratomy.co.jp/support/pdf/dmp20260728.pdf))
- Potentially exposed items: name, address, phone number, gender, date of birth, email, service ID, nickname and X user ID. [Official] ([Takara Tomy, Notice on possible viewing of personal data in the Duel Masters support app (2026.07)](https://www.takaratomy.co.jp/support/pdf/dmp20260728.pdf))
- The vulnerable period was August 1, 2025 to July 13, 2026, affecting up to about 155,000 people; no viewing or abuse was confirmed. [Official] ([Takara Tomy, Notice on possible viewing of personal data in the Duel Masters support app (2026.07)](https://www.takaratomy.co.jp/support/pdf/dmp20260728.pdf))
- The specific flaw type (API, token, etc.) and how it was found were not disclosed. [Reported] ([Rocket Boys Security Measures Lab, Takara Tomy app: data of up to 155,000 people possibly viewable (2026.07)](https://rocket-boys.co.jp/security-measures-lab/takaratomy-app-data-leak-risk-155k/))

## 3. Prevention Checkpoints

- **App API authorization:** Add to pre-release tests whether member-info lookup APIs return only the requester's own data (IDOR).
- **Pre-release review:** Event and support apps that collect personal data go through the same security review as the main game.
- **Data minimization:** Reconsider whether a tournament-entry support app really needs addresses and phone numbers, and cut them.

## References

- Takara Tomy, Notice on Duel Masters support app vulnerability (2026.7.28): https://www.takaratomy.co.jp/support/pdf/dmp20260728.pdf
- Rocket Boys Security Measures Lab, Takara Tomy Duel Masters app (2026.7.30): https://rocket-boys.co.jp/security-measures-lab/takaratomy-app-data-leak-risk-155k/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2 game table
