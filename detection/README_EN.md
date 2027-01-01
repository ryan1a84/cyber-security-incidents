한국어: [README.md](README.md)

# Check and Detection Data

Incident records arranged so that security staff can use them directly for checks and detection. Record date 2027-01-01.

| File | Contents |
|---|---|
| [ioc_EN.csv](ioc_EN.csv) | 1,550 indicators of compromise, 80 incidents, 124 sources |
| [cve_EN.csv](cve_EN.csv), [CVE_EN.md](CVE_EN.md) | 61 CVEs, 50 related incidents |
| [DETECTION_EN.md](DETECTION_EN.md) | 24 detection points by intrusion path |
| [detection_map_EN.csv](detection_map_EN.csv) | 1,241 incidents linked to detection points |

The Korean files (`ioc.csv`, `cve.csv`, `detection_map.csv`) have the same rows in the same order.

## Order

Each file covers all years. All lists follow the [incident lists](../README_EN.md#list): **newest first by incident disclosure date**, Korean and overseas incidents together. The date is in the `incident_date` column. When a row has several incidents, the most recent date is used and the IDs are listed newest first. For CVEs, confirmed incidents come first; if there are only inferred ones, their date is used. DETECTION_EN.md is grouped by intrusion path, and only its examples are sorted by date.

## Using ioc_EN.csv

- Only values printed in the source are included. IPs, domains, URLs and emails are defanged with `[.]` and `hxxp`. To restore them: `sed 's/\[\.\]/./g; s/\[:\]/:/g; s/\[@\]/@/g; s/hxxp/http/g'`
- `use`: `consider blocking` 784 rows, `investigate` 755 rows, `pattern` 11 rows. IPs older than 90 days and values with a false-positive risk are `investigate`. **Check your own logs before blocking, even for `consider blocking`.**
- `relation`: `direct` (seen in that incident), `same campaign`, `same group` (another attack by the same group), `inferred link`. The 15 `inferred link` rows (Douzone, T1) come from attacks on the same product at the same time, and the companies have not confirmed them.
- `evidence`: `official` is the affected organization, an authority or the product vendor; `reported` is a security firm or the press.
- `git-commit` values are 40-character commit IDs. Do not mix them with SHA-1 file hashes. `account` and `filename` values can match normal names.
- For sources with many values, only the key ones are included. The full list is at `source_url`. Do not visit malicious addresses.

## Not included

- Values the source did not publish. The police advisory on the 136 hospitals (7 IPs, 4 emails, 17 hashes) went to related agencies, medical institutions and C-TAS members, and no public copy was found, so only values from public analyses of the same group (NightSpire) are included.
- Parent domains of legitimate services, addresses owned by victims, hashes of legitimate tools, and names of hijacked legitimate accounts.

## detection_map_EN.csv

Linked automatically from the cause text of each record. With `basis` `key example` (112) or `cause text` (425) the items fit the cause; with `path only` (234) or `path undisclosed` (470) they are items common after entry.

License: CC BY 4.0. See [how to credit](../README_EN.md#license-and-attribution).
