# SAYAN FB ATTACK — v2.0
GitHub repository: `FB-Attack-auto-report-`

A Termux-friendly, dark red terminal **report case manager**. It accepts a Facebook
profile/page URL or numeric UID, stores a genuine report category and incident notes,
keeps a local case history, tracks status, exports text summaries, and opens Facebook
Help Center for manual reporting.

## Features
- URL or numeric UID target field
- Seven categories: harassment, fake account/impersonation, scam/fraud,
  threats/violence, hate speech, copyright, and other genuine policy concern
- SQLite local database, case history, detail view, status tracking and deletion
- Export case summary to `exports/`
- Terminal dashboard and local animated status indicator
- Python standard library only

## Termux
```bash
pkg update -y
pkg install python git -y
git clone https://github.com/YOUR_USERNAME/FB-Attack-auto-report-.git
cd FB-Attack-auto-report-
python main.py
```
Replace `YOUR_USERNAME` with your GitHub username.

## GitHub upload
Extract the ZIP, open the `FB-Attack-auto-report-` folder, then upload the files
inside it to the root of your existing repository and commit the changes.

## Safety and behavior
This project does **not** log in to Facebook, submit reports, automate submissions,
mass-report accounts, create fake reports, bypass platform limits, send attack traffic,
or perform DDoS. The animation is a local visual effect only. Reports must be truthful
and submitted manually through Facebook's official reporting flow.

Cases are stored locally in `sayan_cases.db`. Do not store passwords, access tokens,
or unnecessary private information in case notes.

Developer: **SAYAN RHUSTAN** | Platform: Termux / Linux | Python 3
