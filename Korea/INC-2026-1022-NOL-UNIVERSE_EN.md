# [Incident Record] Nol Universe (놀유니버스) (Employee lookup / former Interpark Tour domestic lodging)

> Summary: Employee ID numbers and encrypted passwords, lodging booker information (scale undisclosed). Abnormal external access to employee and booking lookup functions; vulnerability patched.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1022-NOL-UNIVERSE |
| Target | Nol Universe (Employee lookup / former Interpark Tour domestic lodging) |
| Category | Domestic |
| Occurred | 10.19 |
| Disclosed | 10.22 |
| Type | Abnormal access to lookup function |
| Damage | Employee ID numbers and encrypted passwords, lodging booker information (scale undisclosed) |
| Cause | Abnormal external access to employee and booking lookup functions; vulnerability patched |
| Impact Scale | Medium |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack (inferred) |
| Failed Control (practitioner view) | Authentication/authorization (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 10.19: An external attacker abnormally accessed the employee information lookup function and took some employees' names, contact details, employee ID numbers and encrypted passwords used to log in to internal systems. [Reported]
- 10.22: Nol Universe announced the employee data leak. [Reported]
- 10.26: The company posted on its website that the member IDs, names, phone numbers, email addresses, product names, payment amounts and dates of use of former Interpark Tour (인터파크투어) domestic lodging bookers from February 15 to September 8, 2026 had additionally been leaked. The scale was not disclosed. [Official]
- 10.26: After blocking the access path and fixing the security vulnerability, the company requested technical support from KISA and reported to the relevant authorities. [Reported]

## 2. Attack Techniques

- An external attacker abnormally accessed the employee information lookup function and took employee data. [Reported] ([Electronic Times (전자신문), After Nol, now MyRealTrip… string of personal data leaks at travel and lodging platforms (2026.10.29)](https://www.etnews.com/20261029000307))
- The company said it blocked the access path used in the attack and fixed the security vulnerability. [Reported] ([Byline Network (바이라인네트워크), Nol Universe personal data leak widens… from employees to customer data (2026.10.26)](https://byline.network/2026/10/26_2918273-4/))

## 3. Prevention Checkpoints

- **Lookup functions:** Verify on the server the caller's permissions and ownership of the looked-up records in employee and booking lookup APIs. (based on inferred path)
- **Detection:** Set baselines for call volume and record counts per lookup function and catch bulk lookups with real-time alerts.
- **Internal accounts:** Reset all internal accounts matching the leaked encrypted passwords and add two-factor authentication to internal systems.

## References

- Byline Network, Nol Universe personal data leak widens… from employees to customer data (2026.10.26): https://byline.network/2026/10/26_2918273-4/
- Electronic Times, After Nol, now MyRealTrip… string of personal data leaks at travel and lodging platforms (2026.10.29): https://www.etnews.com/20261029000307

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
