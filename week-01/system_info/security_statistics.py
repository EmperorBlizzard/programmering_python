successful_logins = 0
failed_logins = 0
total_logins = successful_logins + failed_logins

print("AUTHENTICATION STATISTICS")
print(f"Successful logins: {successful_logins}")
print(f"Failed logins: {failed_logins}")
print(f"Total logins: {total_logins}")

if total_logins != 0:
    failed_percentage = (failed_logins / total_logins) * 100
    print(f"Failed login percentage: {failed_percentage:.2f}%")


