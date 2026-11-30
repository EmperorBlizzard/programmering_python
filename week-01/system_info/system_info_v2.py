import os
import platform
import socket
from datetime import datetime

def main():
    organization_name = input("Fiktivt organisationsnamn: ").strip()
    analyst_identity = input("Simulerad analytikeridentitet: ").strip()
    inventory_id = input("Inventerings-ID: ").strip()

    inventory_time = datetime.now().astimezone()
    username = os.environ.get("USERNAME") or os.environ.get("USER")
    if not username:
        username = "Not set in process environment"

    system_information = {
        "Inventory date and time": inventory_time.strftime("%Y-%m-%d %H:%M:%S %z"),
        "Hostname": socket.gethostname(),
        "Operating system": platform.system(),
        "OS release": platform.release(),
        "Machine architecture": platform.machine(),
        "Python version": platform.python_version(),
        "Current username": username,
    }

    print("\nSystem Inventory Report")
    print("=" * 28)
    print("Inventory Details")
    print("-" * 28)
    print(f"Organization: {organization_name}")
    print(f"Analyst (simulated): {analyst_identity}")
    print(f"Inventory ID: {inventory_id}")

    print("\nSystem Information")
    print("-" * 28)
    for label, value in system_information.items():
        print(f"{label}: {value}")


if __name__ == "__main__":
    main()