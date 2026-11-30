import os
import platform
import shutil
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

    logical_processors = os.cpu_count()
    disk_location = os.path.abspath(__file__)
    disk_usage = shutil.disk_usage(disk_location)
    disk_usage_percent = disk_usage.used / disk_usage.total * 100 if disk_usage.total else None

    if disk_usage_percent is None:
        capacity_status = "Unavailable"
    elif disk_usage_percent >= 90:
        capacity_status = "Critical (90% or more used)"
    elif disk_usage_percent >= 75:
        capacity_status = "Warning (75% or more used)"
    else:
        capacity_status = "Normal (less than 75% used)"

    system_information = {
        "Inventory date and time": inventory_time.strftime("%Y-%m-%d %H:%M:%S %z"),
        "Hostname": socket.gethostname(),
        "Operating system": platform.system(),
        "OS release": platform.release(),
        "Machine architecture": platform.machine(),
        "Python version": platform.python_version(),
        "Current username": username,
        "Logical processors": logical_processors if logical_processors is not None else "Unavailable",
        "Total disk space": f"{disk_usage.total / (1024 ** 3):.2f} GiB",
        "Used disk space": f"{disk_usage.used / (1024 ** 3):.2f} GiB",
        "Free disk space": f"{disk_usage.free / (1024 ** 3):.2f} GiB",
        "Disk usage": f"{disk_usage_percent:.2f}%" if disk_usage_percent is not None else "Unavailable",
        "Capacity status": capacity_status,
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