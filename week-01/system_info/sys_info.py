import os
import platform
import socket
from datetime import datetime

def main():
    organisation = input("Enter the organisations: ")
    analyst = input("Enter the analyst: ")
    inventory_id = input("Enter the inventory ID: ")

    scan_time = datetime.now().astimezone()
    username = os.environ.get("USERNAME") or os.environ.get("USER")
    if not username:
        username = "Not set in process environment"

    system_information = {
        "Organisation": organisation,
        "Analyst": analyst,
        "Inventory ID": inventory_id,
        "Hostname": socket.gethostname(),
        "Operating system": platform.system(),
        "OS release": platform.release(),
        "Machine architecture": platform.machine(),
        "Python version": platform.python_version(),
        "Current username": username,
        "Scan Time": scan_time.isoformat(sep = " ", timespec='seconds'),
    }

    print("System Information Collector")
    print("-" * 28)
    for label, value in system_information.items():
        print(f"{label}: {value}")


if __name__ == "__main__":
    main()