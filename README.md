# Password Strength Checker

A command-line tool built in Python that analyses how secure a password is using real cybersecurity techniques.

## What it does

- Checks password length
- Checks for uppercase letters, lowercase letters, numbers and symbols
- Gives a score out of 5 based on complexity rules
- Detects if the password appears in a list of commonly used passwords (dictionary attack simulation)
- Gives a final verdict: VERY STRONG, MEDIUM, WEAK, VERY WEAK or COMPROMISED

## Why I built this

This project was built to learn Python while applying real cybersecurity concepts. Dictionary attacks are one of the most common techniques used by hackers to crack passwords — this tool simulates that check alongside standard password complexity rules used by companies worldwide.

## How to run it

Make sure you have Python 3 installed, then:

```
git clone https://github.com/namankumar1399/password-strength-checker.git
cd password-strength-checker
python password_checker.py
```

## Example output

```
================================
   Password Strength Checker
   By Naman Garg — Seneca CYT
================================

Enter a password to check (or 'quit' to exit): password123

===============================
     PASSWORD SECURITY REPORT
===============================
Length      : 11 characters
Uppercase   : False
Lowercase   : True
Number      : True
Symbol      : False
Score       : 3 / 5
-------------------------------
[DANGER] Common password detected!
Hackers will crack this instantly.
Verdict : COMPROMISED
===============================
```

## What I learned

- Python functions, loops, file handling and dictionaries
- Password complexity policies used in real companies
- How dictionary attacks work and why common passwords are dangerous
- Clean code structure using functions

## Technologies used

- Python 3
- Built-in `string` module

## Author

Naman Garg — Computer Systems Technology student at Seneca College, Toronto  
Interested in cybersecurity and ethical hacking  
GitHub: [@namankumar1399](https://github.com/namankumar1399)
