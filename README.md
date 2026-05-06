# 🌐 Browser Automation System (Playwright-based)

## 📌 Overview
This project is a browser automation system built using **Python and Playwright**.  
It automates login-session-based workflows and performs actions on web platforms using a persistent browser context.

The system is designed to demonstrate:
- Browser automation
- Session persistence
- Secure handling of authentication state
- Web interaction using modern automation tools

---

## ⚙️ Features

- Persistent login session support
- Automated browser navigation
- Cookie/session-based authentication handling
- Modular bot structure (easy to extend)
- Error handling for authentication failures
- Headless and non-headless execution support

---

## 🧠 Tech Stack

- Python 3.x
- Playwright
- Async IO
- JSON for configuration/session handling

---

## 📂 Project Structure
project/
├── server.py # Main automation logic
├── bot.py # Bot workflow functions
├── utils.py # Helper functions (if any)
├── requirements.txt # Dependencies
├── README.md
└── .env.example # Sample environment variables

---

## 🚀 How It Works

### 1. First Run (Setup)
- The browser opens in non-headless mode
- User logs in manually
- Session is saved locally using Playwright persistent context

### 2. Future Runs
- Browser reuses saved session
- No login required
- Automation runs directly on authenticated session

---

## 🔐 Security Notes

- No API keys or credentials are hardcoded
- Sensitive files such as:
  - `.env`
  - session storage
  - cookies  
  are excluded from the repository for security reasons

---

## ▶️ Installation

```bash
pip install -r requirements.txt
playwright install
python server.py
