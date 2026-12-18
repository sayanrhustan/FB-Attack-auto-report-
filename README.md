# SAYAN RHUSTAN FB ATTACK v4.0

Termux case manager plus a loopback-only HTTP traffic lab with a HEX-style live monitor.

## Features
- Choose Facebook URL or numeric UID separately.
- Store an incident category: harassment, fake account/impersonation, scam/fraud, threats, hate speech, or copyright.
- Local case history, details, status updates, deletion, dashboard, and text export.
- Custom local test: 1–200 sequential requests, maximum 2 requests/second.
- Continuous local monitor: hard stop at 60 seconds, maximum 2 requests/second.
- Live rows show timestamps, unique request IDs, HEX bytes, actual HTTP status, measured latency, and the real loopback source address.
- Python standard library only; no pip dependencies.

## Termux
```bash
pkg update -y
pkg install python git -y
git clone https://github.com/YOUR_USERNAME/FB-Attack-auto-report-.git
cd FB-Attack-auto-report-
python main.py
```
Replace `YOUR_USERNAME` with your GitHub username.

## GitHub update
Extract the ZIP and upload the files and folders inside `SAYAN-RHUSTAN-FB-ATTACK` to the root of the existing repository. Replace old files and commit.

## Safety boundary
Facebook URL/UID entries are stored as cases only; this app does not log into Facebook or submit reports. The traffic lab is hard-wired to `127.0.0.1:8765` and only tests the bundled local server. It cannot send traffic to Facebook or remote hosts, perform mass-reporting, spam, or DDoS.

Local case database: `appdata/cases.db`
Developer: **SAYAN RHUSTAN**
