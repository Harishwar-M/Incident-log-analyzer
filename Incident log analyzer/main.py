import db
import reports
from datetime import datetime

def menu():
    print("\n🔐 === Cybersecurity Incident Log Analyzer ===")
    print("1️⃣  Add Incident 📝")
    print("2️⃣  View All Incidents 📋")
    print("3️⃣  Search by IP 🔍")
    print("4️⃣  Export Report to CSV 📤")
    print("5️⃣  Plot Incident Types 📊")
    print("0️⃣  Exit 🚪")

def add_incident_flow():
    ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    ip = input("🌐 IP Address: ").strip()
    username = input("👤 Username (optional): ").strip()
    event_type = input("⚠️ Event Type (Login Failure, Malware, Access Denied, etc.): ").strip()
    details = input("🗒️ Details: ").strip()
    db.add_incident(ts, ip, username, event_type, details)
    print("✅ Incident added successfully!")

def view_incidents():
    rows = db.fetch_all_incidents()
    if not rows:
        print("📭 No incidents found.")
        return
    print("\n📋 All Incidents:")
    for row in rows:
        print(f"🆔 {row[0]} | 📅 {row[1]} | 🌐 {row[2]} | 👤 {row[3]} | ⚠️ {row[4]} | 🗒️ {row[5]}")

def search_ip():
    ip = input("🔍 Enter IP to search: ").strip()
    rows = db.search_by_ip(ip)
    if not rows:
        print("❌ No incidents for this IP.")
        return
    print(f"\n📋 Incidents for IP {ip}:")
    for row in rows:
        print(f"🆔 {row[0]} | 📅 {row[1]} | 🌐 {row[2]} | 👤 {row[3]} | ⚠️ {row[4]} | 🗒️ {row[5]}")

def main():
    db.create_tables()
    while True:
        menu()
        choice = input("👉 Choose an option: ").strip()
        if choice == "1":
            add_incident_flow()
        elif choice == "2":
            view_incidents()
        elif choice == "3":
            search_ip()
        elif choice == "4":
            reports.export_to_csv()
        elif choice == "5":
            reports.plot_event_types()
        elif choice == "0":
            print("👋 Goodbye! Stay safe online! 🛡️")
            break
        else:
            print("⚠️ Invalid choice. Try again.")

if __name__ == "__main__":
    main()
1