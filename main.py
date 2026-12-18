import os, sys, time, webbrowser
from pathlib import Path
from database import init_db, create_case, list_cases, get_case, update_status, remove_case, stats

RED="\033[91m"; WHITE="\033[97m"; GREEN="\033[92m"; CYAN="\033[96m"
YELLOW="\033[93m"; GREY="\033[90m"; RESET="\033[0m"; BOLD="\033[1m"
NAME="SAYAN FB ATTACK"; HELP="https://www.facebook.com/help/"
CATEGORIES={
"1":"Harassment or bullying",
"2":"Fake account / impersonation",
"3":"Scam or fraud",
"4":"Threats or violence",
"5":"Hate speech",
"6":"Copyright / intellectual property",
"7":"Other genuine policy concern"
}
STATUSES=("Draft","Ready for manual review","Submitted manually","Resolved","Closed")
EXPORT=Path(__file__).resolve().parent/"exports"

def clear():
    os.system("cls" if os.name=="nt" else "clear")

def pause():
    input(f"\n{GREY}Press ENTER to continue...{RESET}")

def animate(label):
    frames=(" [      ]"," [=     ]"," [==    ]"," [===   ]"," [ ==== ]"," [  === ]")
    for i in range(12):
        sys.stdout.write(f"\\r{CYAN}{label:<25}{WHITE}{frames[i%len(frames)]}{RESET}")
        sys.stdout.flush(); time.sleep(.06)
    print(f"\\r{GREEN}{label:<25}[  OK  ]{RESET}")

def logo():
    print(RED+BOLD+r"""
   ███████╗ █████╗ ██╗   ██╗ █████╗ ███╗   ██╗
   ██╔════╝██╔══██╗╚██╗ ██╔╝██╔══██╗████╗  ██║
   ███████╗███████║ ╚████╔╝ ███████║██╔██╗ ██║
   ╚════██║██╔══██║  ╚██╔╝  ██╔══██║██║╚██╗██║
   ███████║██║  ██║   ██║   ██║  ██║██║ ╚████║
   ╚══════╝╚═╝  ╚═╝   ╚═╝   ╚═╝  ╚═╝╚═╝  ╚═══╝
""" + RESET)
    print(f"{WHITE}{BOLD}             {NAME}  v2.0{RESET}")
    print(f"{GREY}          TERMUX REPORT CASE MANAGER{RESET}")
    print(RED+"━"*58+RESET)
    print(YELLOW+" LOCAL CASE TOOLS ONLY  |  NO AUTO-SPAM / NO ATTACKS "+RESET)
    print(RED+"━"*58+RESET)

def header(title):
    clear(); logo(); print(f"\n{CYAN}// {title.upper()}{RESET}\n")

def parse_target(raw):
    s=raw.strip()
    if s.isdigit() and len(s)>=5: return ("Facebook UID",s)
    t=s.lower()
    if t.startswith("https://"): s=s[8:]; t=s.lower()
    elif t.startswith("http://"): s=s[7:]; t=s.lower()
    if any(t.startswith(x) for x in ("facebook.com/","www.facebook.com/","m.facebook.com/")):
        return ("Facebook URL","https://"+s)
    return None

def add_case():
    header("Create report case")
    target=parse_target(input("Facebook URL or numeric UID: "))
    if not target:
        print(RED+"Invalid target. Enter a Facebook URL or numeric UID."+RESET); pause(); return
    print("\nSELECT A GENUINE REPORT CATEGORY")
    for k,v in CATEGORIES.items(): print(f" {RED}[{k}]{RESET} {v}")
    category=CATEGORIES.get(input("\nCategory: ").strip())
    if not category:
        print(RED+"Invalid category."+RESET); pause(); return
    details=input("Incident details: ").strip()
    if len(details)<8:
        print(RED+"Add more detail before saving."+RESET); pause(); return
    evidence=input("Evidence file path (optional): ").strip()
    animate("SAVING CASE LOCALLY")
    cid=create_case(target[0],target[1],category,details,evidence)
    print(f"\n{GREEN}CASE #{cid} SAVED. No report was sent.{RESET}"); pause()

def history():
    header("Case history")
    rows=list_cases()
    if not rows: print(GREY+"No saved cases."+RESET)
    for r in rows:
        print(f"\n{RED}#{r['id']}{RESET} {WHITE}{r['category']}{RESET}")
        print(" Target:",r["target_type"],r["target"])
        print(" Status:",r["status"],"| Created:",r["created_at"])
        print(" Details:",r["details"][:100])
        print(GREY+"─"*58+RESET)
    pause()

def details():
    header("View case")
    try: cid=int(input("Case ID: "))
    except ValueError: print("Invalid ID."); pause(); return
    r=get_case(cid)
    if not r: print("Case not found.")
    else:
        for k in ("id","target_type","target","category","details","evidence","status","created_at"):
            print(f"{CYAN}{k}:{RESET} {r[k] or '(none)'}")
    pause()

def status_update():
    header("Update case status")
    try: cid=int(input("Case ID: "))
    except ValueError: print("Invalid ID."); pause(); return
    for i,s in enumerate(STATUSES,1): print(f"[{i}] {s}")
    try: new=STATUSES[int(input("New status: "))-1]
    except (ValueError,IndexError): print("Invalid status."); pause(); return
    print(GREEN+"Updated."+RESET if update_status(cid,new) else RED+"Case not found."+RESET)
    pause()

def export_case():
    header("Export case summary")
    try: cid=int(input("Case ID: "))
    except ValueError: print("Invalid ID."); pause(); return
    r=get_case(cid)
    if not r: print("Case not found."); pause(); return
    EXPORT.mkdir(exist_ok=True)
    p=EXPORT/f"case-{cid}.txt"
    p.write_text(
        f"SAYAN FB ATTACK — CASE #{r['id']}\nCreated: {r['created_at']}\n"
        f"Target type: {r['target_type']}\nTarget: {r['target']}\n"
        f"Category: {r['category']}\nStatus: {r['status']}\n\n"
        f"Details:\n{r['details']}\n\nEvidence path: {r['evidence']}\n\n"
        "No report was submitted by this app. Submit only truthful reports manually.\n",
        encoding="utf-8")
    animate("EXPORTING CASE FILE"); print(GREEN+"Saved:"+RESET,p); pause()

def dashboard():
    header("System dashboard")
    s=stats()
    for k,v in s.items(): print(f"{CYAN}{k:<25}{WHITE}{v}{RESET}")
    print(f"\n{GREY}Mode: LOCAL ONLY | Network reporting: DISABLED")
    print("Automatic report loops: NOT AVAILABLE")
    print("Storage: sayan_cases.db"+RESET)
    pause()

def open_help():
    header("Official reporting")
    print("Facebook Help Center:",HELP)
    print("Use the profile/page menu and choose the relevant report option.")
    if input("\nOpen Help Center? (y/N): ").lower()=="y": webbrowser.open(HELP)
    pause()

def delete_case():
    header("Delete saved case")
    try: cid=int(input("Case ID: "))
    except ValueError: print("Invalid ID."); pause(); return
    if input("Type DELETE to confirm: ")=="DELETE":
        print("Deleted." if remove_case(cid) else "Case not found.")
    else: print("Cancelled.")
    pause()

def main():
    init_db()
    while True:
        header("Main control")
        print(f"""
 {RED}[1]{WHITE} CREATE REPORT CASE
 {RED}[2]{WHITE} CASE HISTORY
 {RED}[3]{WHITE} VIEW CASE DETAILS
 {RED}[4]{WHITE} UPDATE CASE STATUS
 {RED}[5]{WHITE} EXPORT CASE SUMMARY
 {RED}[6]{WHITE} SYSTEM DASHBOARD
 {RED}[7]{WHITE} FACEBOOK HELP CENTER
 {RED}[8]{WHITE} DELETE SAVED CASE
 {RED}[0]{WHITE} EXIT
""")
        c=input(f"{CYAN}SAYAN >> {RESET}").strip()
        if c=="1": add_case()
        elif c=="2": history()
        elif c=="3": details()
        elif c=="4": status_update()
        elif c=="5": export_case()
        elif c=="6": dashboard()
        elif c=="7": open_help()
        elif c=="8": delete_case()
        elif c=="0": print("SYRU signing off, boss Sayan."); break
        else: print(RED+"Invalid option."+RESET); time.sleep(.6)

if __name__=="__main__":
    try: main()
    except KeyboardInterrupt: print("\nStopped safely.")
