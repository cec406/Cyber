# Grizzly Password Checker (GUI)

**Lightweight Desktop Password Strength & Leak Checker**  
Built by **Grizzly System Engineering** – East Helena, Montana

A simple, 100% local, offline GUI tool that helps users check if a password is weak, common, or appears in known leaked lists — without ever sending data over the internet.

Perfect for:
- Home users testing passwords during setup or education
- Small businesses in Helena & Montana showing employees password risks
- IT pros demonstrating weak/reused password dangers before recommending better practices

**Critical Warnings**  
- **Educational/testing use only** — NEVER enter real, active passwords (even locally).  
- Use a password manager (Bitwarden, 1Password, etc.) for actual secrets.  
- This tool does **not** guarantee security — it’s an awareness tool, not a full security solution.

## Features
- Masked password input field
- Checks against a local common/leaked passwords list (top 1M recommended)  
- Basic strength scoring: length, uppercase/lowercase, numbers, special characters  
- Result labels (Strong / Moderate / Weak / DANGEROUS); color display is best-effort
- Lists specific issues (e.g., "No numbers", "Too short")  
- "Generate Strong Password" button for quick random suggestions  
- Built with Python + Tkinter (no extra installs needed beyond Python itself)

## Requirements
- Python 3.8+ (widely available on Windows, macOS, Linux)  
- Tkinter (included with Python on Windows/macOS; on Linux may need `sudo apt install python3-tk`)  
- A common passwords wordlist file named `common_passwords.txt` in the same folder

## Installation & Setup

1. **Download the tool**

   ```sh
   git clone https://github.com/cec406/Cyber.git
   cd Cyber/GrizzlySE/SecurityTools/password_checker
   ```

2. **Check the local common-password list** (required for list comparisons)  
The included `common_passwords.txt` is a blank placeholder, so it cannot detect common passwords as shipped. Before testing list comparisons, obtain a wordlist, review its terms, and save it under that name:
- **Recommended (top 1 million)**:  
  https://github.com/danielmiessler/SecLists/raw/master/Passwords/Common-Credentials/10-million-password-list-top-1000000.txt  
- Smaller/fast option (top 10k):  
  https://github.com/danielmiessler/SecLists/raw/master/Passwords/Common-Credentials/10k-most-common.txt  

The GUI looks for `common_passwords.txt` beside the script, and tries fallback names only if that file is absent. A blank file does not trigger a fallback or a missing-file warning. The CLI reads `common_passwords.txt` from the current directory.

3. **Run the tool**

   ```sh
   python grizzly_password_checker_gui.py
   ```

The command-line version is [`grizzly_password_checker.py`](grizzly_password_checker.py); run it from this folder so it can find the local list.

## How to Use
1. Type or paste a test password (characters hidden for privacy)  
2. Click "Check Strength" or press Enter  
3. View instant feedback: strength level, score, issues, and whether it’s in a leaked list  
4. Click "Generate Strong" for a random 16-character suggestion  

**Example outcomes** depend on the loaded list and the scoring rules. A list match is labeled DANGEROUS; a non-match only means the value was not found in that local file. Do not use example or generated values as real passwords.

## Why This Tool?
Unlike online checkers that send your input to servers, this runs entirely on your machine.  
It’s a quick, free way to demonstrate password risks — ideal for client education sessions, home setups, or small business awareness training.

## About Grizzly System Engineering
Home-based in **East Helena, Montana**, we provide reliable IT solutions statewide:
- Cybersecurity audits & penetration testing  
- Secure network setup (including Starlink)  
- Custom coding, automation & applications  
- Computer repair, data recovery, server builds  

**Website**: https://grizzlyse.com  
**Email**: info@grizzlyse.com  
**Phone/Text**: (406) 439-8127  

Need help with password managers, MFA rollout, or a full security review? Get in touch — we serve Helena, East Helena, and all of Montana.

Made with 🐻 in the Montana mountains.

**License**: MIT – free to use, modify, and share (attribution appreciated).
