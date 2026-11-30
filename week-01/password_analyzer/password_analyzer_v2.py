from getpass import getpass


MIN_LENGTH = 15
SPECIAL_CHARACTERS = "!@#$%^&*()-_+=?"

# getpass döljer inmatningen. Lösenordet skrivs inte ut eller sparas.
test_passwords = [
    "Password123",
    "SecurityTraining2026!",
    "short",
    "cybersecuritytraining2026",
    "CYBERSECURITY2026!",
    "CyberSecurityTraining!",
    "SecureDevelopment2026#",
    "admin123"
]

count = 0
passed_password = 0
failed_password = 0


for password in test_passwords:
    # Varje variabel beskriver om ett enskilt policykrav är uppfyllt.
    has_minimum_length = len(password) >= MIN_LENGTH
    has_uppercase = False
    has_lowercase = False
    has_digit = False
    has_special = False

    # Gå igenom lösenordet och leta efter teckentyperna som policyn kräver.
    for character in password:
        if character.isupper():
            has_uppercase = True

        if character.islower():
            has_lowercase = True

        if character.isdigit():
            has_digit = True

        if character in SPECIAL_CHARACTERS:
            has_special = True

    # Samla alla krav och resultat för att kunna visa status för vart och ett.
    checks = [
        (f"Minst {MIN_LENGTH} tecken", has_minimum_length),
        ("Minst en versal", has_uppercase),
        ("Minst en gemen", has_lowercase),
        ("Minst ett siffertecken", has_digit),
        ("Minst ett tillåtet specialtecken", has_special),
    ]

    # Lägg till en avvikelse för varje krav som inte är uppfyllt.
    findings = []
    for check_name, is_compliant in checks:
        if not is_compliant:
            findings.append(check_name)

    # Skriv ut resultat, aldrig själva lösenordet.
    print(f"\nPolicykontroller for password nr. {(count + 1)}:")
    for check_name, is_compliant in checks:
        if is_compliant:
            print(f"[OK] {check_name}")
        else:
            print(f"[SAKNAS] {check_name}")

    print(f"\nAntal identifierade avvikelser: {len(findings)}")

    if len(findings) == 0:
        print("Samlad policystatus: COMPLIANT")
        passed_password += 1
    else:
        print("Samlad policystatus: NON-COMPLIANT")
        failed_password += 1

    count += 1



print("\nSammanfattning av antal passwords")
print(f"Antal analyserade lösenord: {count}")
print(f"Antal goodkända lösenord: {passed_password}")
print(f"Antal underkända lösenord: {failed_password}")
print(f"Andel godkända lösenord i procent: {(passed_password / count) * 100}% ")