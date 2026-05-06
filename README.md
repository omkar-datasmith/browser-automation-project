# 🌐 Browser Automation System (Playwright-based)

## 📌 Overview
This project is a browser automation system built using **Python and Playwright**.  
It automates login-session-based workflows and performs actions on web platforms using a persistent browser context.

It demonstrates:
- Browser automation using Playwright
- Session persistence across runs
- Secure authentication state handling
- Modular and extensible bot architecture
- Robust web interaction workflows

---

## ⚙️ Features

- 🔐 Persistent login session support
- 🌐 Automated browser navigation
- 🍪 Cookie/session-based authentication handling
- 🧩 Modular bot workflow design
- ⚠️ Error handling for login/session failures
- 🖥️ Supports both headless and non-headless modes

---

## 🧠 Tech Stack

- Python 3.x
- Playwright
- AsyncIO
- JSON (configuration & session storage)

---

## 📂 Project Structure
project/
├── server.py # Main automation logic
├── bot.py # Bot workflow functions
├── utils.py # Helper utilities (if any)
├── requirements.txt # Dependencies
├── README.md # Documentation
└── .env.example # Sample environment variables

---

## 🚀 How It Works

### 1. First Run (Setup)
- Browser launches in non-headless mode
- User logs in manually
- Session data is saved locally (persistent context)

### 2. Subsequent Runs
- Saved session is reused
- No login required
- Automation runs directly on authenticated session

---

## 🔐 Security Notes

- No credentials or API keys are hardcoded
- Sensitive files are excluded from the repository:
  - `.env`
  - session storage files
  - cookies / auth state files

Add these to `.gitignore`:


---

## ▶️ Installation & Setup

```bash
pip install -r requirements.txt
playwright install
python server.py
