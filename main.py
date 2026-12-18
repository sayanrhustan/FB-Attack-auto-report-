import os, sys, time, webbrowser
from pathlib import Path
from database import init_db, create_case, list_cases, get_case, update_status, remove_case, stats

R="\\033[91m"; W="\\033[97m"; G="\\033[92m"; C="\\033[96m"; Y="\\033[93m"; X="\\033[0m"
HELP="https://www.facebook.com/help/"
CATS={"1":"Harassment or bullying","2":"Fake account / impersonation","3":"Scam or fraud","4":"Threats or violence","5":"Hate speech","6":"Copyright / intellectual property"}
STATUSES=("Draft","Ready for manual review","Submitted manually","Resolved","Closed")
EXPORT=Path(__file__).resolve().parent/"exports"

def clear(): os.system("cls" if os.name=="nt" else "clear")
def pause(): input("\\nPress ENTER to continue...")
def banner():
    clear()
    print(R+r"""  ███████╗ █████╗ ██╗   ██╗ █████╗ ███╗   ██╗
  ██╔════╝██╔══██╗╚██╗ ██╔╝██╔══██╗████╗  ██║
  ███████╗███████║ ╚████╔╝ ███████║██╔██╗ ██║
  ╚════██║██╔══██║  ╚██╔╝  ██╔══██║██║╚██╗██║
  ███████║██║  ██║   ██║   ██║  ██║██║ ╚████║
  ╚══════╝╚═╝  ╚═╝   ╚═╝   ╚═╝  ╚═╝╚═╝  ╚═══╝"""+X)
    print(W+"           SAYAN FB ATTACK v3.0"+X)
    print(C+"        TERMUX REPORT CASE CONSOLE"+X)
    print(R+"━"*56+X)
    print(Y+" LIVE LOCAL MONITOR | NO AUTO-SPAM / NO ATTACKS "+X)
    print(R+"━"*56+X)

def animate(label):
    frames=(" [      ]"," [=     ]"," [==    ]"," [===   ]"," [ ==== ]"," [  === ]")
    for i in range(12):
        sys.stdout.write("\\r"+C+label.ljust(24)+W+frames[i%6]+X); sys.stdout.flush(); time.sleep(.06)
    print("\\r"+G+label.ljust(24)+"[  OK  ]"+X)

def target_input():
    print(W+"SELECT TARGET TYPE"+X+"\\n[1] Facebook URL\\n[2] Facebook UID")
    ch=input("SAYAN >> ").strip()
    if ch=="1":
        s=input("Facebook URL: ").strip()
        t=s.lower().removeprefix("https://").removeprefix("http://")
        if t.startswith(("facebook.com/","www.facebook.com/","m.facebook.com/")): return ("Facebook URL","https://"+t)
    elif ch=="2":
        s=input("Facebook UID: ").strip()
        if s.isdigit() and len(s)>=5: return ("Facebook UID",s)
    return None

def new_case():
    banner(); print(C+"// CREATE REPORT CASE"+X)
    target=target_input()
    if not target: print(R+"Invalid URL/UID."+X); pause(); return
    print("\\nSELECT REPORT CATEGORY")
    for k,v in CATS.items(): print(f"[{k}] {v}")
    cat=CATS.get(input("Category: ").strip())
    if not cat: print(R+"Invalid category."+X); pause(); return
    details=input("Incident details: ").strip()
    if len(details)<8: print(R+"Add more detail."+X); pause(); return
    evidence=input("Evidence file path (optional): ").strip()
    animate("SAVING CASE LOCALLY")
    cid=create_case(target[0],target[1],cat,details,evidence)
    print(G+f"CASE #{cid} SAVED. No Facebook report was sent."+X); pause()

def history():
    banner(); rows=list_cases()
    if not rows: print("No cases yet.")
    for a in rows:
        print(f"\\n{R}CASE-{a['id']:05d}{X} | {a['category']} | {a['status']}")
        print(f"Target: {a['target_type']} / {a['target']} | {a['created_at']}")
        print("Local event: DATABASE_RECORD_FOUND")
        print("-"*56)
    pause()

def monitor():
    banner(); rows=list_cases()
    print(C+"// LIVE LOCAL ACTIVITY MONITOR"+X)
    print(Y+"Only actual local app events are shown; no network reports are sent."+X+"\\n")
    if not rows: print("No activity yet. Create a case first.")
    for a in rows[:30]:
        print(G+f"[{a['created_at']}] CASE-{a['id']:05d}"+X)
        print(f" EVENT=LOCAL_CASE_SAVED | TYPE={a['target_type']}")
        print(f" CATEGORY={a['category']} | STATUS={a['status']}")
        print(" RESULT=DATABASE_READ_SUCCESS")
        print("-"*56)
    print(f"Total local cases: {len(rows)}")
    print(Y+"No fake IP addresses, fake sent counts, or fabricated attack successes."+X)
    pause()

def view_case():
    banner()
    try: cid=int(input("Case ID: "))
    except ValueError: print("Invalid ID"); pause(); return
    a=get_case(cid)
    if not a: print("Not found.")
    else:
        for k in ("id","target_type","target","category","details","evidence","status","created_at"): print(f"{k}: {a[k]}")
    pause()

def set_status():
    banner()
    try: cid=int(input("Case ID: "))
    except ValueError: print("Invalid ID"); pause(); return
    for i,s in enumerate(STATUSES,1): print(f"[{i}] {s}")
    try: s=STATUSES[int(input("Status: "))-1]
    except (ValueError,IndexError): print("Invalid status"); pause(); return
    print("Updated." if update_status(cid,s) else "Case not found."); pause()

def export_case():
    banner()
    try: cid=int(input("Case ID: "))
    except ValueError: print("Invalid ID"); pause(); return
    a=get_case(cid)
    if not a: print("Not found."); pause(); return
    EXPORT.mkdir(exist_ok=True); p=EXPORT/f"case-{cid}.txt"
    p.write_text("\\n".join(f"{k}: {a[k]}" for k in a.keys())+"\\n\\nNo report was sent by this app.\\n",encoding="utf-8")
    animate("EXPORTING SUMMARY"); print("Saved:",p); pause()

def dashboard():
    banner()
    for k,v in stats().items(): print(f"{k}: {v}")
    print("\\nMODE=LOCAL ONLY | FACEBOOK API=NOT CONNECTED | ATTACK TRAFFIC=NONE")
    pause()

def official_help():
    banner(); print(HELP)
    if input("Open Facebook Help Center? (y/N): ").lower()=="y": webbrowser.open(HELP)
    pause()

def delete_case():
    banner()
    try: cid=int(input("Case ID: "))
    except ValueError: print("Invalid ID"); pause(); return
    if input("Type DELETE to confirm: ")=="DELETE": print("Deleted." if remove_case(cid) else "Not found.")
    else: print("Cancelled.")
    pause()

def main():
    init_db()
    actions={"1":new_case,"2":history,"3":monitor,"4":view_case,"5":set_status,"6":export_case,"7":dashboard,"8":official_help,"9":delete_case}
    while True:
        banner()
        print("[1] CREATE REPORT CASE\\n[2] CASE HISTORY\\n[3] LIVE ACTIVITY MONITOR\\n[4] VIEW CASE\\n[5] UPDATE STATUS\\n[6] EXPORT SUMMARY\\n[7] DASHBOARD\\n[8] FACEBOOK HELP CENTER\\n[9] DELETE CASE\\n[0] EXIT")
        c=input(C+"SAYAN >> "+X).strip()
        if c=="0": print("SYRU signing off, boss Sayan."); break
        if c in actions: actions[c]()
        else: print("Invalid option."); time.sleep(.5)

if __name__=="__main__":
    try: main()
    except KeyboardInterrupt: print("\\nStopped safely.")
