from datetime import datetime
import config

def show_alert(data):
    print("\n🚨 SECURITY ALERT 🚨")
    for ip, attempts in data.items():
        print(f"Brute force detected from {ip} ({attempts} attempts)")

def write_report(data):
    with open(config.REPORT_FILE, "w", encoding="utf-8") as f:
        f.write("==== INCIDENT REPORT ====\n")
        f.write(f"Generated: {datetime.now()}\n\n")

        for ip, attempts in data.items():
            f.write(f"IP Address : {ip}\n")
            f.write(f"Attempts   : {attempts}\n")
            f.write("Risk Level : HIGH\n")
            f.write("Action     : Block IP via firewall\n")
            f.write("-------------------------\n")