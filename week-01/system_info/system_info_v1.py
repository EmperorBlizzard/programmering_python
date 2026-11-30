import os
import platform
import socket
from datetime import datetime

def main():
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

    print("System Information Collector")
    print("-" * 28)
    for label, value in system_information.items():
        print(f"{label}: {value}")


if __name__ == "__main__":
    main()