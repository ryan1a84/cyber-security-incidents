# [Incident Record] Mercor (AI data labeling, second breach, US)

> Summary: Work platform down for days; customers incl. Google and Anthropic paused work; data loss undisclosed. Unauthorized activity in parts of its infrastructure; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1215-MERCOR-2 |
| Target | Mercor (AI data labeling, second breach, US) |
| Category | Overseas |
| Occurred | Late 11 |
| Disclosed | 12.15 |
| Type | Unauthorized access |
| Damage | Work platform down for days; customers incl. Google and Anthropic paused work; data loss undisclosed |
| Cause | Unauthorized activity in parts of its infrastructure; path undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-29 |

## 1. Incident Overview

- The attack came in late November, and from 11.30 workers could not log in to the platform. [Reported]
- Forbes first reported it on 12.15. On 12.17 the CEO confirmed that limited parts of the infrastructure were affected and contained within 24 hours. [Reported]
- Google and Anthropic reportedly paused work. Anthropic said it had no evidence that its models or customer data were compromised. [Reported]
- Separate from the March LiteLLM-linked breach (INC-2026-0331-MERCOR). [Reported]

## 2. Attack Techniques

- The type of incident and intrusion method are undisclosed. The company declined to say what data, if any, was taken. [Reported] ([TechCrunch, Mercor acknowledges customers paused projects after security incident (2026.12.17)](https://techcrunch.com/2026/12/17/mercor-acknowledges-customers-paused-projects-after-security-incident/))
- Where we looked: TechCrunch, Forbes.

## 3. Prevention Checkpoints

- **Cause undisclosed:** As this is the second breach in a year, first confirm that key rotation and checks for leftover access from the first one were finished.
- **Labeling vendors:** Share only the data a task needs and get deletion confirmed when it ends.

## References

- TechCrunch, Mercor acknowledges customers paused projects after security incident (2026.12.17): https://techcrunch.com/2026/12/17/mercor-acknowledges-customers-paused-projects-after-security-incident/
- Forbes, Mercor hack report on Google and OpenAI (2026.12.15): https://www.forbes.com/sites/richardnieva/2026/12/15/mercor-hack-google-openai/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
