# 📡 Website Uptime Checker

Check if a website is up, measure response time and status code, and optionally watch it repeatedly with alerts in the terminal.

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white) ![Copyright](https://img.shields.io/badge/Copyright-All%20Rights%20Reserved-red?style=for-the-badge) ![Cyber Solution BD](https://img.shields.io/badge/Cyber%20Solution%20BD-Abu%20Talha-0ea5e9?style=for-the-badge)

## ✨ Features
- Simple CLI for beginners, JSON output for experts
- Zero dependencies — Python standard library only
- Clear, practical results with safety guidance

## 🚀 Usage
```bash
python uptimecheck.py https://example.com
python uptimecheck.py example.com --watch 10 --interval 60
```

## 🧪 Tests
```bash
python -m unittest discover -s tests -v
```

## 🛡️ Safety
Use only on your own systems/files or systems you have permission to test.

Made by **Abu Talha — Cyber Solution BD** · https://github.com/talha441


## 📘 Run Guide / চালানোর গাইডলাইন

### Requirements
- Python 3.10 or newer
- No extra packages to install (standard library only)

### Step 1 — Download
Click **Code → Download ZIP** on GitHub, then unzip the folder. Or clone:
```bash
git clone <this-repository-url>
cd <repository-folder>
```

### Step 2 — Run
Use the exact command in the **Usage** section above. On Windows use `python`, on Mac/Linux/Termux use `python3` if `python` does not work.

### Step 3 — Test (optional, proves it works)
```bash
python -m unittest discover -s tests -v
```
All tests should show **OK**.

### Troubleshooting
- **Python not found:** install Python from python.org and tick “Add Python to PATH”.
- **Permission error:** run from your own user folder, not a system folder.
- **Network tools:** check internet connection and that the website/API is online.
- **Safety:** only scan/test your own website, app, files or systems you have written permission to test.

### সাহায্য
সমস্যা হলে GitHub-এ Issue খুলুন: https://github.com/talha441

## © Copyright
Copyright © 2026 Abu Talha — Cyber Solution BD. **All Rights Reserved.** Copying, reusing, modifying, distributing or selling this code without written permission is prohibited.

## 📖 বিস্তারিত গাইডলাইন / Detailed Guideline

### আগে যা install লাগবে / Prerequisites
- **Python 3.10+** — computer: https://www.python.org/downloads/ ; মোবাইলে Termux (F-Droid থেকে), তারপর:
```bash
pkg install python git -y
```
- আর কোনো package লাগবে না (standard library only), যদি উপরে অন্য কিছু না বলা থাকে।

### Step 1 — Download
```bash
git clone https://github.com/talha441/website-uptime-checker.git
```

### Step 2 — Folder-এ ঢোকো
```bash
cd website-uptime-checker
```

### Step 3 — Run করো
```bash
python uptimecheck.py --help
```
Help দেখে নিজের দরকারমতো command দাও। উপরের Usage-এ ready example দেওয়া আছে। Windows-এ `python`, Mac/Linux/Termux-এ কাজ না করলে `python3`।

### Step 4 — Test
```bash
python -m unittest discover -s tests -v
```
`OK` আসলে সব ঠিক।

### সমস্যা হলে / Troubleshooting
- `python not found` → Python install করো; Termux-এ `pkg install python -y`
- `git not found` → Termux-এ `pkg install git -y`; computer-এ https://git-scm.com
- তবু সমস্যা হলে এই repo-র **Issues**-এ screenshot দিয়ে লেখো।
