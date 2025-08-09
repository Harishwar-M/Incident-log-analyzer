import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
import db
import reports

# --- Add Incident Function ---
def add_incident():
    ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    ip = ip_entry.get().strip()
    username = username_entry.get().strip()
    event_type = event_type_entry.get().strip()
    details = details_entry.get().strip()

    if not ip or not event_type:
        messagebox.showerror("⚠️ Error", "IP and Event Type are required!")
        return

    db.add_incident(ts, ip, username, event_type, details)
    messagebox.showinfo("✅ Success", "Incident added successfully!")
    clear_entries()
    load_incidents()

# --- Load incidents into table ---
def load_incidents():
    for row in tree.get_children():
        tree.delete(row)
    rows = db.fetch_all_incidents()
    for r in rows:
        tree.insert("", tk.END, values=r)

# --- Search by IP ---
def search_ip():
    ip = search_entry.get().strip()
    if not ip:
        load_incidents()
        return
    rows = db.search_by_ip(ip)
    for row in tree.get_children():
        tree.delete(row)
    for r in rows:
        tree.insert("", tk.END, values=r)

# --- Export to CSV ---
def export_csv():
    reports.export_to_csv()
    messagebox.showinfo("📤 Export", "Report exported as 'incident_report.csv'.")

# --- Plot Incident Types ---
def plot_chart():
    reports.plot_event_types()

# --- Clear input fields ---
def clear_entries():
    ip_entry.delete(0, tk.END)
    username_entry.delete(0, tk.END)
    event_type_entry.delete(0, tk.END)
    details_entry.delete(0, tk.END)

# --- Main Window ---
root = tk.Tk()
root.title("🔐 Cybersecurity Incident Log Analyzer")
root.geometry("900x600")
root.configure(bg="#f0f0f0")

db.create_tables()

# --- Input Frame ---
input_frame = tk.LabelFrame(root, text="📝 Add Incident", font=("Arial", 12, "bold"), padx=10, pady=10, bg="#f0f0f0")
input_frame.pack(fill="x", padx=10, pady=5)

tk.Label(input_frame, text="🌐 IP Address:", bg="#f0f0f0").grid(row=0, column=0, sticky="w")
ip_entry = tk.Entry(input_frame, width=20)
ip_entry.grid(row=0, column=1)

tk.Label(input_frame, text="👤 Username:", bg="#f0f0f0").grid(row=0, column=2, sticky="w")
username_entry = tk.Entry(input_frame, width=20)
username_entry.grid(row=0, column=3)

tk.Label(input_frame, text="⚠️ Event Type:", bg="#f0f0f0").grid(row=1, column=0, sticky="w")
event_type_entry = tk.Entry(input_frame, width=20)
event_type_entry.grid(row=1, column=1)

tk.Label(input_frame, text="🗒️ Details:", bg="#f0f0f0").grid(row=1, column=2, sticky="w")
details_entry = tk.Entry(input_frame, width=20)
details_entry.grid(row=1, column=3)

tk.Button(input_frame, text="✅ Add", command=add_incident, bg="green", fg="white").grid(row=2, column=1, pady=5)
tk.Button(input_frame, text="🧹 Clear", command=clear_entries, bg="orange", fg="white").grid(row=2, column=2, pady=5)

# --- Search Frame ---
search_frame = tk.Frame(root, bg="#f0f0f0")
search_frame.pack(fill="x", padx=10, pady=5)

tk.Label(search_frame, text="🔍 Search by IP:", bg="#f0f0f0").pack(side="left")
search_entry = tk.Entry(search_frame, width=20)
search_entry.pack(side="left", padx=5)
tk.Button(search_frame, text="🔎 Search", command=search_ip, bg="#2196F3", fg="white").pack(side="left", padx=5)
tk.Button(search_frame, text="📄 Show All", command=load_incidents, bg="#9C27B0", fg="white").pack(side="left", padx=5)

# --- Table Frame ---
table_frame = tk.Frame(root)
table_frame.pack(fill="both", expand=True, padx=10, pady=5)

columns = ("ID", "Timestamp", "IP", "Username", "Event Type", "Details")
tree = ttk.Treeview(table_frame, columns=columns, show="headings")
for col in columns:
    tree.heading(col, text=col)
    tree.column(col, width=120)
tree.pack(fill="both", expand=True)

# --- Bottom Buttons ---
bottom_frame = tk.Frame(root, bg="#f0f0f0")
bottom_frame.pack(fill="x", pady=5)

tk.Button(bottom_frame, text="📤 Export to CSV", command=export_csv, bg="#4CAF50", fg="white").pack(side="left", padx=10)
tk.Button(bottom_frame, text="📊 Plot Chart", command=plot_chart, bg="#FF9800", fg="white").pack(side="left", padx=10)
tk.Button(bottom_frame, text="🚪 Exit", command=root.destroy, bg="red", fg="white").pack(side="right", padx=10)

# --- Load initial data ---
load_incidents()

root.mainloop()
