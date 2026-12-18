# SAYAN FB ATTACK v3.1
Termux report case manager with URL/UID selection and a live local activity monitor.

## Features
- Separate Facebook URL and numeric UID input
- Six report categories: harassment, fake/impersonation, scam/fraud, threats,
  hate speech, copyright
- SQLite case history, case details, status tracking, summary export
- Live monitor displays actual local database events
- Dashboard and Facebook Help Center shortcut
- Python standard library only

## Termux
```bash
pkg update -y
pkg install python git -y
git clone https://github.com/YOUR_USERNAME/FB-Attack-auto-report-.git
cd FB-Attack-auto-report-
python main.py
```

## GitHub update
Extract the ZIP and upload the files inside the project folder to the root
of your existing repository, then commit changes.

## Important
This program does not send Facebook reports, automate mass-reporting, create
fake success events, fabricate IP addresses, send spam, or perform DDoS.
Live monitoring shows genuine local app/database events only. Submit truthful
reports manually through Facebook's official reporting flow.

Local database: `sayan_cases.db`. Do not store passwords or access tokens.
Developer: SAYAN RHUSTAN
