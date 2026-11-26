# Fake Job / Internship Scam Detector

A rule-based cybersecurity tool that analyzes job/internship postings
(text, email, or WhatsApp message content) and flags common scam indicators,
producing a risk score and a plain-English explanation.

## Why this project

Fake job/internship scams (upfront fee requests, WhatsApp-only recruiters,
fake offer letters) are one of the most common frauds targeting students and
job seekers. This tool automates the checks a careful person would do
manually, so anyone can paste a posting and get an instant risk assessment.

## How it works

The engine (`detector.py`) runs 9 independent red-flag detectors against the
posting text:

1. Payment/fee requests (registration fee, security deposit, etc.)
2. Requests for sensitive personal info (Aadhaar, bank details, OTP)
3. WhatsApp-only contact with no official email
4. Free email domain (Gmail/Yahoo) instead of a company domain
5. Urgency/pressure language ("apply within 2 hours")
6. Unrealistic salary for a fresher/intern role
7. Grammar/formatting anomalies typical of scam templates
8. No verifiable company website or LinkedIn presence
9. Vague, too-easy role descriptions ("no interview required")

Each triggered check adds weighted points to a total score (capped at 100),
which maps to:
- **0–19: Low Risk**
- **20–49: Medium Risk**
- **50–100: High Risk**

## Tech stack

- Python 3
- Flask (web interface)
- Regex-based rule engine (no external API required — runs fully offline)

## How to run it

1. Install dependencies:
   ```
   pip install -r requirements.txt
   ```
   (If you see an "externally managed environment" error, use:
   `pip install -r requirements.txt --break-system-packages`)

2. Run the app:
   ```
   python app.py
   ```

3. Open your browser to:
   ```
   http://localhost:5000
   ```

4. Paste any job/internship posting text into the box and click
   **Analyze Posting** to see the risk report.

## Testing the logic directly (no web server needed)

```
python detector.py
```
This runs a built-in sample scam posting through the engine and prints the
raw analysis result to the console — useful for quickly checking the scoring
logic or for a command-line demo.

## Possible extensions (for future work)

- Add a machine learning classifier (TF-IDF + Naive Bayes) trained on a
  labeled dataset of real vs. fake postings, and compare its accuracy
  against the rule-based engine.
- Add WHOIS domain-age lookup for any company website mentioned in the post.
- Add a browser extension or WhatsApp bot front-end for easier everyday use.
- Log analyzed postings to build a small community-reported scam database.

## Disclaimer

This is an educational cybersecurity project. It is a decision-support aid,
not a guarantee — always independently verify a job offer's legitimacy
before making any payment or sharing personal information.
