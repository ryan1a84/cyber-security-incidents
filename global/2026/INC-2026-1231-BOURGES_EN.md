# [Incident Record] City of Bourges (city website, France)

> Summary: Home page defaced and unreachable; no leak confirmed. Website changed without permission; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1231-BOURGES |
| Target | City of Bourges (city website, France) |
| Category | Overseas |
| Occurred | 12.31 |
| Disclosed | 12.31 |
| Type | Defacement |
| Damage | Home page defaced and unreachable; no leak confirmed |
| Cause | Website changed without permission; path undisclosed |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2027-01-02 |

## 1. Incident Overview

- 12.31: The home page was replaced with text aimed at the interior minister, who comes from the city. [Reported]
- An attacker using the name 0xRuby claimed it. [Claimed]
- Paris prosecutors are checking whether one person is behind recent attacks on public sites. [Reported]

## 2. Attack Techniques

- The intrusion method and flaw type are undisclosed. [Reported] ([Économie Matin, Bourges city website attacked (French) (2027.1.1)](https://www.economiematin.fr/bourges-cyberattaque-site-mairie-1-janvier-2027))
- Where we looked: Économie Matin.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Check CMS admin accounts and plugin versions first.
- **Defacement watch:** Compare the home page hash every few minutes and fall back to a static page on change.

## References

- Économie Matin, Bourges city website attacked (French) (2027.1.1): https://www.economiematin.fr/bourges-cyberattaque-site-mairie-1-janvier-2027

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
