users = [
    {
        "username": "anna.andersson",
        "role": "user",
        "mfa_enabled": True,
        "days_since_login": 12,
        "failed_logins": 0,
        "enabled": True
    },
    {
        "username": "erik.johansson",
        "role": "user",
        "mfa_enabled": True,
        "days_since_login": 4,
        "failed_logins": 2,
        "enabled": True
    },
    {
        "username": "admin.svensson",
        "role": "admin",
        "mfa_enabled": False,
        "days_since_login": 3,
        "failed_logins": 8,
        "enabled": True
    },
    {
        "username": "maria.nilsson",
        "role": "user",
        "mfa_enabled": True,
        "days_since_login": 120,
        "failed_logins": 1,
        "enabled": True
    },
    {
        "username": "admin.lindberg",
        "role": "admin",
        "mfa_enabled": True,
        "days_since_login": 45,
        "failed_logins": 0,
        "enabled": True
    },
    {
        "username": "peter.karlsson",
        "role": "user",
        "mfa_enabled": True,
        "days_since_login": 2,
        "failed_logins": 6,
        "enabled": True
    },
    {
        "username": "former.employee",
        "role": "user",
        "mfa_enabled": False,
        "days_since_login": 180,
        "failed_logins": 0,
        "enabled": False
    },
    {
        "username": "service.operator",
        "role": "user",
        "mfa_enabled": True,
        "days_since_login": 1,
        "failed_logins": 0,
        "enabled": True
    }
]


print("USER ACCOUNT SECURITY AUDIT")
print("=" * 40)

# Counters show how many accounts have each status in the report.
status_counts = {
    "CRITICAL": 0,
    "HIGH": 0,
    "MEDIUM": 0,
    "INFORMATIONAL": 0,
    "COMPLIANT": 0
}

for user in users:
    print(f"\nUsername: {user['username']}")
    print(f"Role: {user['role']}")
    print(f"MFA enabled: {user['mfa_enabled']}")
    print(f"Days since login: {user['days_since_login']}")
    print(f"Failed logins: {user['failed_logins']}")
    print(f"Enabled: {user['enabled']}")

    findings = []

    if not user["enabled"]:
        findings.append("INFORMATIONAL - Account is disabled")
        status_counts["INFORMATIONAL"] += 1
    else:
        if user["role"] == "admin" and not user["mfa_enabled"]:
            findings.append("CRITICAL - Active administrative account without MFA")

        if user["role"] == "user" and not user["mfa_enabled"]:
            findings.append("HIGH - Active regular user account without MFA")

        if user["role"] == "admin" and user["days_since_login"] >= 30:
            findings.append("HIGH - Active administrative account inactive for at least 30 days")

        if user["days_since_login"] >= 90:
            findings.append("MEDIUM - Active account inactive for at least 90 days")

        if user["failed_logins"] >= 5:
            findings.append("MEDIUM - Active account has at least 5 failed logins")

        if findings:
            for finding in findings:
                print(finding)

                severity = finding.split(" - ", 1)[0]
                status_counts[severity] += 1
        else:
            print("[COMPLIANT] - No security deviations found")
            status_counts["COMPLIANT"] += 1

    print("-" * 40)

print("\nSUMMARY")
print("-" * 40)
print(f"Total accounts: {len(users)}")
print(f"Aktive accounts: {sum(1 for u in users if u.get("enabled"))}")
print(f"Inactive accounts: {sum(1 for u in users if not u.get("enabled"))}")
for severity in ["CRITICAL", "HIGH", "MEDIUM", "INFORMATIONAL", "COMPLIANT"]:
    print(f"{severity}: {status_counts[severity]}")
