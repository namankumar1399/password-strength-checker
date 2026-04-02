# ================================================
# Password Strength Checker
# Author : Naman Garg
# Program: Computer Systems Technology — Seneca
# About  : Checks password strength using length,
#          complexity rules and a common password
#          dictionary attack simulation
# ================================================

import string

# --- Function 1: Load common passwords from file ---
def load_common_passwords(filename):
    common = []
    with open(filename, "r") as file:
        for line in file:
            common.append(line.strip())
    return common

# --- Function 2: Analyse the password ---
def check_password(password, common_passwords):
    results = {}

    results["length"]     = len(password)
    results["is_common"]  = password.lower() in common_passwords
    results["has_upper"]  = any(c in string.ascii_uppercase for c in password)
    results["has_lower"]  = any(c in string.ascii_lowercase for c in password)
    results["has_number"] = any(c in string.digits for c in password)
    results["has_symbol"] = any(c in string.punctuation for c in password)

    score = 0
    if results["length"] >= 8: score += 1
    if results["has_upper"]:   score += 1
    if results["has_lower"]:   score += 1
    if results["has_number"]:  score += 1
    if results["has_symbol"]:  score += 1
    results["score"] = score

    return results

# --- Function 3: Print the final report ---
def print_report(results):
    print("\n===============================")
    print("     PASSWORD SECURITY REPORT  ")
    print("===============================")
    print("Length      :", results["length"], "characters")
    print("Uppercase   :", results["has_upper"])
    print("Lowercase   :", results["has_lower"])
    print("Number      :", results["has_number"])
    print("Symbol      :", results["has_symbol"])
    print("Score       :", results["score"], "/ 5")
    print("-------------------------------")

    if results["is_common"]:
        print("[DANGER] Common password detected!")
        print("Hackers will crack this instantly.")
        print("Verdict : COMPROMISED")
    elif results["score"] == 5:
        print("Verdict : VERY STRONG")
    elif results["score"] >= 3:
        print("Verdict : MEDIUM — try adding symbols or numbers")
    elif results["score"] >= 2:
        print("Verdict : WEAK")
    else:
        print("Verdict : VERY WEAK")

    print("===============================")

# --- Main program ---
print("================================")
print("   Password Strength Checker    ")
print("   By Naman Garg — Seneca CYT   ")
print("================================")

common_passwords = load_common_passwords("common_passwords.txt")

while True:
    password = input("\nEnter a password to check (or 'quit' to exit): ")
    if password.lower() == "quit":
        print("Goodbye!")
        break
    results = check_password(password, common_passwords)
    print_report(results)