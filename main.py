#!/usr/bin/env python3
"""SAYAN RHUSTAN FB ATTACK — Facebook case manager + localhost test lab.
Facebook URL/UID values are stored as cases only. Traffic tests target only
this program's bundled 127.0.0.1 service.
"""
import os, sys, time, json, secrets, urllib.request, webbrowser
from pathlib import Path
from datetime import datetime
from database import init_db, create_case, list_cases, get_case, update_status, remove_case, stats
from local_lab import start_server, stop_server, events, clear_events

APP='SAYAN RHUSTAN FB ATTACK'
R='\033[91m'; W='\033[97m'; G='\033[92m'; C='\033[96m'; Y='\033[93m'; M='\033[95m'; D='\033[90m'; X='\033[0m'; B='\033[1m'
CATS={'1':'Harassment / bullying','2':'Fake account / impersonation','3':'Scam / fraud','4':'Threats / violence','5':'Hate speech','6':'Copyright / intellectual property'}
STATUSES=('Draft','Ready for manual review','Submitted manually','Resolved','Closed')
LOCAL='http://127.0.0.1:8765/lab/ping'
BASE=Path(__file__).resolve().parent


def clear(): os.system('cls' if os.name=='nt' else 'clear')
def pause(): input(f'\n{D}Press ENTER to continue...{X}')
def banner():
    clear()
    print(R+B+'╔══════════════════════════════════════════════╗'+X)
    print(R+B+'║'+W+B+'                 S A Y A N                  '+R+'║'+X)
    print(R+B+'║'+C+B+'            RHUSTAN FB ATTACK               '+R+'║'+X)
    print(R+B+'║'+D+'                    v4.0                    '+R+'║'+X)
    print(R+B+'╚══════════════════════════════════════════════╝'+X)
    print(D+'  TERMUX CASE CONSOLE  |  HEX TRAFFIC LAB'+X)
    print(Y+'  FACEBOOK CASES: MANUAL ONLY  |  LAB: LOCALHOST ONLY'+X)
    print(R+'━'*48+X)

def header(title):
    banner(); print(f'\n{C}{B}:: {title.upper()}{X}\n')

def animate(label, duration=.6):
    frames=('[      ]','[=     ]','[==    ]','[===   ]','[ ==== ]','[  === ]','[   == ]')
    end=time.monotonic()+duration; i=0
    while time.monotonic()<end:
        sys.stdout.write(f'\r{C}{label:<24}{W}{frames[i%len(frames)]}{X}'); sys.stdout.flush(); time.sleep(.07); i+=1
    print(f'\r{G}{label:<24}[  OK  ]{X}')

def choose_target():
    print(W+B+'SELECT FACEBOOK TARGET TYPE'+X)
    print(f' {R}[1]{W} URL\n {R}[2]{W} UID')
    choice=input(f'\n{C}SAYAN >> {X}').strip()
    if choice=='1':
        raw=input('Facebook profile/page URL: ').strip()
        test=raw.lower()
        if test.startswith('https://'): raw=raw[8:]; test=raw.lower()
        elif test.startswith('http://'): raw=raw[7:]; test=raw.lower()
        if test.startswith(('facebook.com/','www.facebook.com/','m.facebook.com/')):
            return 'Facebook URL','https://'+raw
    elif choice=='2':
        uid=input('Facebook UID: ').strip()
        if uid.isdigit() and len(uid)>=5: return 'Facebook UID',uid
    return None

def create_case_ui():
    header('Create report case')
    target=choose_target()
    if not target: print(R+'Invalid URL or UID.'+X); pause(); return
    print('\n'+W+B+'SELECT REPORT CATEGORY'+X)
    for k,v in CATS.items(): print(f' {R}[{k}]{W} {v}')
    cat=CATS.get(input(f'\n{C}CATEGORY >> {X}').strip())
    if not cat: print(R+'Invalid category.'+X); pause(); return
    details=input('Incident details: ').strip()
    if len(details)<8: print(R+'Please add more detail.'+X); pause(); return
    evidence=input('Evidence file path (optional): ').strip()
    animate('SAVING CASE LOCALLY')
    cid=create_case(target[0],target[1],cat,details,evidence)
    print(f'\n{G}{B}CASE #{cid} SAVED{X}')
    print(Y+'No Facebook report was transmitted. Submit genuine reports manually.'+X); pause()

def history():
    header('Case history'); rows=list_cases()
    if not rows: print(D+'No saved cases.'+X)
    for a in rows:
        print(f'\n{R}CASE-{a["id"]:05d}{X}  {W}{a["category"]}{X}')
        print(f'  TARGET  : {a["target_type"]} / {a["target"]}')
        print(f'  STATUS  : {a["status"]} | {a["created_at"]}')
        print(f'  DETAILS : {a["details"][:90]}')
        print(D+'─'*48+X)
    pause()

def view_case():
    header('View case')
    try: cid=int(input('Case ID: ').strip())
    except ValueError: print(R+'Invalid ID.'+X); pause(); return
    a=get_case(cid)
    if a is None: print(R+'Case not found.'+X)
    else:
        for k in ('id','target_type','target','category','details','evidence','status','created_at'):
            print(f'{C}{k.upper():12}{X}: {a[k] or "(not supplied)"}')
    pause()

def update_case_ui():
    header('Update case status')
    try: cid=int(input('Case ID: ').strip())
    except ValueError: print(R+'Invalid ID.'+X); pause(); return
    for i,s in enumerate(STATUSES,1): print(f' [{i}] {s}')
    try: status=STATUSES[int(input('New status: ').strip())-1]
    except (ValueError,IndexError): print(R+'Invalid status.'+X); pause(); return
    print(G+'Updated.'+X if update_status(cid,status) else R+'Case not found.'+X); pause()

def export_case():
    header('Export case summary')
    try: cid=int(input('Case ID: ').strip())
    except ValueError: print(R+'Invalid ID.'+X); pause(); return
    a=get_case(cid)
    if a is None: print(R+'Case not found.'+X); pause(); return
    folder=BASE/'exports'; folder.mkdir(exist_ok=True); path=folder/f'case-{cid}.txt'
    path.write_text('\n'.join(f'{k}: {a[k] or "(not supplied)"}' for k in a.keys())+'\n\nNo report was transmitted by this application.\n',encoding='utf-8')
    animate('EXPORTING SUMMARY'); print(G+'Saved: '+str(path)+X); pause()

def hex_line(rid,status,elapsed,source):
    hexd=' '.join(f'{b:02X}' for b in bytes.fromhex(rid))
    print(f'{G}[{datetime.now().strftime("%H:%M:%S.%f")[:-3]}]{X} RID={M}{rid.upper()}{X} HEX={C}{hexd}{X} HTTP={G}{status}{X} {elapsed:7.2f}ms SRC={source}')

def local_request():
    rid=secrets.token_hex(4)
    req=urllib.request.Request(f'{LOCAL}?rid={rid}',headers={'User-Agent':'SAYAN-RHUSTAN-LOCAL-LAB/4.0'})
    started=time.perf_counter()
    try:
        with urllib.request.urlopen(req,timeout=2) as response:
            payload=json.loads(response.read().decode())
            elapsed=(time.perf_counter()-started)*1000
            hex_line(rid,response.status,elapsed,payload.get('source','127.0.0.1'))
            return response.status==200
    except Exception as exc:
        print(R+f'RID={rid.upper()} LOCAL_REQUEST_ERROR={exc}'+X); return False

def traffic_lab():
    header('Local traffic lab')
    print(Y+'DESTINATION LOCKED: '+LOCAL+X)
    print(D+'Requests can only reach this app\'s own 127.0.0.1 server.'+X+'\n')
    print(f' {R}[1]{W} Custom request count (1–200, sequential, max 2/sec)')
    print(f' {R}[2]{W} Continuous monitor (maximum 60 seconds, max 2/sec)')
    print(f' {R}[0]{W} Back')
    choice=input(f'\n{C}MODE >> {X}').strip()
    if choice=='0': return
    if choice=='1':
        try:
            total=int(input('Request count (1–200): ').strip())
            if not 1<=total<=200: raise ValueError
        except ValueError: print(R+'Enter a number from 1 to 200.'+X); pause(); return
        seconds=None
    elif choice=='2':
        total=None; seconds=60
        print(Y+'Continuous mode auto-stops after 60 seconds. Ctrl+C also stops it.'+X)
    else: print(R+'Invalid mode.'+X); pause(); return
    clear_events(); animate('STARTING LOCAL SERVER')
    print('\n'+C+B+'LIVE HEX REQUEST STREAM'+X)
    print(D+'Timestamp | unique request ID | actual HTTP status | measured latency'+X+'\n')
    sent=ok=failed=0; started=time.monotonic()
    try:
        while (total is None or sent<total) and (seconds is None or time.monotonic()-started<seconds):
            if local_request(): ok+=1
            else: failed+=1
            sent+=1
            print(D+f'  PROGRESS {sent}/{total if total is not None else "CONTINUOUS"}  SUCCESS={ok}  FAILED={failed}'+X)
            time.sleep(.5)
    except KeyboardInterrupt: print('\n'+Y+'Stopped by user.'+X)
    print(f'\n{W}{B}LOCAL TEST SUMMARY{X}')
    print(f'Requests sent to localhost : {sent}')
    print(G+f'HTTP success               : {ok}'+X)
    print(R+f'Failed                     : {failed}'+X)
    print(D+'No request was sent to Facebook or any remote host.'+X); pause()

def live_monitor():
    header('Live HEX monitor'); rows=events()
    if not rows: print(D+'No events yet. Run the Local Traffic Lab first.'+X)
    for e in rows[-40:]:
        hexd=' '.join(f'{b:02X}' for b in bytes.fromhex(e['request_id']))
        print(f'{G}{e["time"]}{X} RID={M}{e["request_id"].upper()}{X} HEX={C}{hexd}{X} HTTP={G}{e["status"]}{X} SRC={e["source"]}')
    print('\n'+Y+'These are actual local HTTP events, not fabricated IPs or sent counts.'+X); pause()

def dashboard():
    header('System dashboard')
    for k,v in stats().items(): print(f'{C}{k:<27}{W}{v:>6}{X}')
    print(f'\n{M}LOCAL LAB EVENTS{X}: {len(events())}')
    print(D+'Facebook API: NOT CONNECTED\nExternal targets: BLOCKED\nTraffic destination: 127.0.0.1:8765\nDatabase: appdata/cases.db'+X); pause()

def official_help():
    header('Facebook official help'); print('https://www.facebook.com/help/')
    if input('Open Help Center? (y/N): ').strip().lower()=='y': webbrowser.open('https://www.facebook.com/help/')
    pause()

def delete_case():
    header('Delete case')
    try: cid=int(input('Case ID: ').strip())
    except ValueError: print(R+'Invalid ID.'+X); pause(); return
    if input('Type DELETE to confirm: ').strip()=='DELETE': print(G+'Deleted.'+X if remove_case(cid) else R+'Not found.'+X)
    else: print('Cancelled.')
    pause()

def main():
    init_db(); server,thread=start_server()
    actions={'1':create_case_ui,'2':history,'3':traffic_lab,'4':live_monitor,'5':view_case,'6':update_case_ui,'7':export_case,'8':dashboard,'9':official_help,'10':delete_case}
    try:
        while True:
            banner()
            print(f'''\n {R}[1]{W}  CREATE FACEBOOK REPORT CASE
 {R}[2]{W}  CASE HISTORY
 {R}[3]{W}  LOCAL TRAFFIC LAB
 {R}[4]{W}  LIVE HEX MONITOR
 {R}[5]{W}  VIEW CASE DETAILS
 {R}[6]{W}  UPDATE CASE STATUS
 {R}[7]{W}  EXPORT CASE SUMMARY
 {R}[8]{W}  SYSTEM DASHBOARD
 {R}[9]{W}  FACEBOOK HELP CENTER
 {R}[10]{W} DELETE CASE
 {R}[0]{W}  EXIT\n''')
            choice=input(f'{C}SAYAN >> {X}').strip()
            if choice=='0': print(G+'SYRU signing off, boss Sayan.'+X); break
            action=actions.get(choice)
            if action: action()
            else: print(R+'Invalid option.'+X); time.sleep(.5)
    finally:
        stop_server(server); thread.join(timeout=2)

if __name__=='__main__':
    try: main()
    except KeyboardInterrupt: print('\nStopped safely.')
