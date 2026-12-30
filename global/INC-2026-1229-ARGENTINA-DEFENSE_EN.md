# [Incident Record] Argentina Ministry of Defense and Army (mail server, Argentina)

> Summary: Seven mail accounts including the defense minister and army chief; about 20GB reportedly taken. VPN remote access with valid passwords.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1229-ARGENTINA-DEFENSE |
| Target | Argentina Ministry of Defense and Army (mail server, Argentina) |
| Category | Overseas |
| Occurred | 12.16 |
| Disclosed | 12.29 |
| Type | Account takeover |
| Damage | Seven mail accounts including the defense minister and army chief; about 20GB reportedly taken |
| Cause | VPN remote access with valid passwords |
| Impact Scale | Medium |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Accounts/keys/sessions |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-30 |

## 1. Incident Overview

- 12.16: A senior officer's mailbox was breached first. More access followed on 12.23 to 12.24. [Reported]
- Seven accounts were disabled and the VPN portal closed. Reports rest on internal army documents; there is no official statement. [Reported]
- People claiming the attack say they hold 19GB and 144,000 personnel records. This is unverified. [Claimed]

## 2. Attack Techniques

- The attacker entered the VPN with valid passwords. Connections came from France. How the passwords were obtained is undisclosed. [Reported] ([Perfil, alleged cyberattack on the Defense Ministry (2026.12.29)](https://www.perfil.com/actualidad/el-ministerio-de-defensa-denuncio-un-presunto-ciberataque-donde-fue-vulnerado-el-correo-del-ministro-carlos-presti-aJlOc3P0efWi))
- Where we looked: Perfil, Canal 26 (citing Infobae and Clarín).

## 3. Prevention Checkpoints

- **VPN:** Require MFA for remote access and mail, and block logins from unusual countries.
- **Mail export:** Alert on full mailbox downloads.

## References

- Perfil, alleged cyberattack on the Defense Ministry (2026.12.29): https://www.perfil.com/actualidad/el-ministerio-de-defensa-denuncio-un-presunto-ciberataque-donde-fue-vulnerado-el-correo-del-ministro-carlos-presti-aJlOc3P0efWi
- Canal 26, seven accounts disabled and 20GB transferred (2026.12.29): https://canal26.com/politica/2026/12/29/alerta-por-un-posible-hackeo-en-el-ministerio-de-defensa-7-cuentas-deshabilitadas-y-20-gb-de-informacion-transferida

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
