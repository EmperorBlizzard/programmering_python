username = "emil"
failed_logins = 3
mfa_enabled = True
risk_score = 0.75

info = [username, failed_logins, mfa_enabled, risk_score]

for i in info:
    print(type(i))