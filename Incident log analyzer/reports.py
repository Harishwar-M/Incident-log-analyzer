import pandas as pd
import matplotlib.pyplot as plt
import db

def export_to_csv(filename="incident_report.csv"):
    rows = db.fetch_all_incidents()
    df = pd.DataFrame(rows, columns=["ID", "Timestamp", "IP", "Username", "Event Type", "Details"])
    df.to_csv(filename, index=False)
    print(f"[+] Report exported to {filename}")

def plot_event_types():
    rows = db.fetch_all_incidents()
    if not rows:
        print("No incidents to plot.")
        return
    df = pd.DataFrame(rows, columns=["ID", "Timestamp", "IP", "Username", "Event Type", "Details"])
    counts = df["Event Type"].value_counts()
    counts.plot(kind="bar", color="skyblue")
    plt.title("Incident Types Frequency")
    plt.xlabel("Event Type")
    plt.ylabel("Count")
    plt.show()
