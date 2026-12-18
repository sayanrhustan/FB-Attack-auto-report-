import os
import webbrowser
from database import init_db, add_case, get_cases, update_case, delete_case

RED = "\033[91m"
WHITE = "\033[97m"
GREEN = "\033[92m"
RESET = "\033[0m"

REASONS = {
    "1": "Impersonation",
    "2": "Harassment",
    "3": "Scam / Fraud",
    "4": "Copyright",
    "5": "Other",
}

def clear():
    os.system("cls" if os.name == "nt" else "clear")

def banner():
    clear()
    print(RED + r"""
  ███████╗ █████╗ ██╗   ██╗ █████╗ ███╗   ██╗
  ██╔════╝██╔══██╗╚██╗ ██╔╝██╔══██╗████╗  ██║
  ███████╗███████║ ╚████╔╝ ███████║██╔██╗ ██║
  ╚════██║██╔══██║  ╚██╔╝  ██╔══██║██║╚██╗██║
  ███████║██║  ██║   ██║   ██║  ██║██║ ╚████║
  ╚══════╝╚═╝  ╚═╝   ╚═╝   ╚═╝  ╚═╝╚═╝  ╚═══╝
""" + RESET)
    print(WHITE + "          SAYAN FB ATTACK v1.0" + RESET)
    print(RED + "       REPORT CASE MANAGER" + RESET)
    print("-" * 46)

def pause():
    input("\nPress ENTER to continue...")

def create_case():
    print("\n--- CREATE REPORT CASE ---")
    url = input("Facebook profile/page URL: ").strip()
    if not url.startswith(("https://facebook.com/",
                           "https://www.facebook.com/",
                           "https://m.facebook.com/")):
        print(RED + "Please enter a valid Facebook URL." + RESET)
        return

    print("\nChoose a genuine report reason:")
    for key, value in REASONS.items():
        print(f"[{key}] {value}")
    reason = REASONS.get(input("Reason: ").strip())
    if not reason:
        print(RED + "Invalid reason." + RESET)
        return

    evidence = input("Evidence notes (no passwords/private credentials): ").strip()
    case_id = add_case(url, reason, evidence)
    print(GREEN + f"Case #{case_id} saved." + RESET)

def show_cases():
    rows = get_cases()
    if not rows:
        print("No cases saved yet.")
        return
    for row in rows:
        print("-" * 46)
        print(f"ID:       {row[0]}")
        print(f"URL:      {row[1]}")
        print(f"Reason:   {row[2]}")
        print(f"Evidence: {row[3] or '(none)'}")
        print(f"Status:   {row[4]}")
        print(f"Created:  {row[5]}")

def change_status():
    try:
        case_id = int(input("Case ID: ").strip())
    except ValueError:
        print("Enter a numeric case ID.")
        return
    print("Statuses: Pending / Submitted / Resolved / Closed")
    status = input("New status: ").strip()
    if status not in {"Pending", "Submitted", "Resolved", "Closed"}:
        print("Unknown status.")
        return
    if update_case(case_id, status):
        print(GREEN + "Status updated." + RESET)
    else:
        print("Case not found.")

def remove_case():
    try:
        case_id = int(input("Case ID to delete: ").strip())
    except ValueError:
        print("Enter a numeric case ID.")
        return
    confirm = input(f"Delete case #{case_id}? (y/N): ").strip().lower()
    if confirm == "y":
        print("Deleted." if delete_case(case_id) else "Case not found.")

def main():
    init_db()
    while True:
        banner()
        print("""
 [1] CREATE REPORT CASE
 [2] VIEW REPORT HISTORY
 [3] UPDATE CASE STATUS
 [4] DELETE CASE
 [5] OPEN FACEBOOK HELP CENTER
 [0] EXIT
""")
        choice = input("SAYAN >> ").strip()
        if choice == "1":
            create_case()
        elif choice == "2":
            show_cases()
        elif choice == "3":
            change_status()
        elif choice == "4":
            remove_case()
        elif choice == "5":
            webbrowser.open("https://www.facebook.com/help/")
        elif choice == "0":
            print("SYRU signing off.")
            break
        else:
            print("Invalid option.")
        pause()

if __name__ == "__main__":
    main()
