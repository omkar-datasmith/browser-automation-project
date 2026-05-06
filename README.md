# Auto Bidding Bot (LinkedIn & X)

## Overview

This project automates detection of hiring posts and generates personalized freelance bid comments.

## Tech Stack

* n8n (workflow automation)
* Python + Playwright (browser automation)
* Groq API (AI comment generation)
* SQLite (deduplication)

## Features

* Detects hiring posts using keywords
* Generates human-like AI comments
* Avoids duplicate commenting
* Simulates human behavior (typing, delays, scrolling)
* Uses persistent login sessions

## Setup Instructions

1. Install dependencies:
   pip install -r requirements.txt
   playwright install

2. Start server:
   uvicorn server:app --host 127.0.0.1 --port 8000

3. Import workflow.json into n8n

4. Add Groq API key

5. Execute workflow

## Notes

* CAPTCHA may appear due to platform security
* System is designed to mimic human behavior and reduce detection risk
* Rate limits are implemented for safety

## Future Improvements

* Proxy integration
* Multi-account rotation
* AI-based post relevance scoring
