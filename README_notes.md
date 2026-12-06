# Project Notes

## Objective
Practise a repeatable, safe first-pass workflow for suspicious email triage.

## Files
- `sample_email.txt` — fictional training email.
- `analyze_email.py` — offline script that extracts visible addresses, URLs, and urgency terms.
- `analysis_checklist.md` — manual investigation checklist.
- `incident_report.md` — example triage report.

## Run the script
Requires Python 3.

```bash
python analyze_email.py
```

Run it from this repository directory. The script reads only the included
local sample and does not connect to the internet.

## Learning outcomes
- Recognize common social-engineering indicators.
- Understand why From and Reply-To fields should be compared.
- Record URLs without visiting them.
- Write a concise, evidence-based triage report.

## Limitations
This is a beginner lab, not an email security product. It does not parse
raw MIME, validate SPF/DKIM/DMARC, follow redirects, or determine whether
a sender or URL is malicious. Do not use its output as the sole basis for
security decisions.
