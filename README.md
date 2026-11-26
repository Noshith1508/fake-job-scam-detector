# Fake Job / Internship Scam Detector

A small web tool that checks a job or internship posting for common scam signs and gives it a
**risk score from 0 to 100**, with the exact reasons behind the score.

Fake offers that ask for a "registration fee", collect Aadhaar or bank details, or only reach you on
WhatsApp are a common way students lose money. Most people cannot verify every message they
receive, so this tool automates the checks a careful person would do by hand.

Built with Python and Flask. It is rule-based, runs fully offline and needs no paid service or API key.

## Screenshots

| Genuine posting: 0 / 100 (Low) | Unrealistic fresher salary: 25 / 100 (Medium) |
|---|---|
| ![Low risk result](docs/screenshots/low-risk-genuine-posting.png) | ![Medium risk result](docs/screenshots/medium-risk-unrealistic-salary.png) |

| Fee request using a brand name: 55 / 100 (High) | Every red flag at once: 100 / 100 (High) |
|---|---|
| ![High risk result](docs/screenshots/high-risk-fee-request.png) | ![High risk result with all flags](docs/screenshots/high-risk-all-red-flags.png) |

## How it works

Paste the text of a posting. Nine independent checks scan it. Each check that fires adds points, the
total is capped at 100, and the page lists every reason that contributed.

| # | Check | What it looks for | Points |
|---|---|---|---|
| 1 | Payment request | registration fee, security deposit, processing fee, refundable deposit, "pay Rs ..." | 35 |
| 2 | Personal information | Aadhaar, PAN card, bank account number, OTP, CVV, card details | 30 |
| 3 | Contact channel | WhatsApp-only contact with no official email (20), or only a personal phone number (10) | 20 / 10 |
| 4 | Free email domain | recruiter writing from gmail.com, yahoo.com, hotmail.com and similar | 20 |
| 5 | Urgency language | "apply within", "limited seats", "offer expires", "urgent hiring" | 15 |
| 6 | Unrealistic salary | Rs. 50,000 or more offered for a fresher, intern or no-experience role | 25 |
| 7 | Grammar and formatting | repeated "!!!", extra spaces, repeated words (two or more) | 10 |
| 8 | No verifiable presence | no company website and no LinkedIn page | 15 |
| 9 | Vague role | "data entry", "work from home", "earn daily", "no interview required" | 10 |

| Score | Level | Meaning |
|---|---|---|
| 0 to 19 | Low | No major red flags. Still verify independently. |
| 20 to 49 | Medium | Some suspicious signs. Verify the company before going further. |
| 50 to 100 | High | Strong scam indicators. Do not pay or share personal documents. |

### Results on ten sample postings

| Sample posting | Score | Level |
|---|---|---|
| Genuine corporate internship | 0 | Low |
| Genuine startup internship | 0 | Low |
| Vague posting with no verification details | 15 | Low |
| Recruiter using a free email domain | 20 | Medium |
| Urgency language with a vague role | 25 | Medium |
| Unrealistic salary for a fresher | 25 | Medium |
| Fee request using a well-known brand name | 55 | High |
| Personal information request, WhatsApp only | 75 | High |
| Classic WhatsApp job scam | 95 | High |
| Extreme scam, all nine checks triggered | 100 | High |

The scores rise with the number and severity of red flags. They come from hand-written sample
postings, so they show correct behaviour on those samples, not measured accuracy on real-world data.

## Getting started

You need Python 3.9 or newer.

```bash
git clone https://github.com/Noshith1508/fake-job-scam-detector.git
cd fake-job-scam-detector

python -m venv .venv
.venv\Scripts\activate          # Windows
# source .venv/bin/activate     # macOS / Linux

pip install -r requirements.txt
python app.py
```

Open http://127.0.0.1:5000, paste a posting and press **Analyze Posting**.

You can also use the engine without the web page:

```python
from detector import analyze_posting

result = analyze_posting("Pay Rs. 500 registration fee. WhatsApp only: 9876543210. Offer expires today!!!")
print(result["score"], result["risk_level"])
for reason in result["reasons"]:
    print("+", reason["points"], reason["reason"])
```

## Project structure

```
app.py               Flask web server
detector.py          the nine checks and the scoring engine
templates/index.html input form and colour-coded report
requirements.txt     Python dependency (Flask)
docs/screenshots/    images used in this README
```

## Limitations

* Rule-based: it matches fixed phrases and patterns, so a scammer who rewords a demand (for example
  "joining amount" instead of "registration fee") can slip past it, and a genuine posting can occasionally
  pick up a few points.
* English text only.
* It does not check whether a company or website really exists.
* It is a decision aid, not a guarantee. Always verify an offer through the company's official channels.
  If you have been scammed, report it at https://cybercrime.gov.in or call 1930.

## Ideas for future work

* A machine-learning classifier trained on a real labelled dataset, combined with the rule score
* Look-alike domain detection (for example `amaz0n-careers.com`) and website-age checks
* Reading text from screenshots with OCR, since most scam offers arrive as images
* Tailored safety advice for each triggered flag
* Hindi and Telugu keyword support
* Deployment to a cloud host

## Author

P. Noshith Manikanta, Information Technology, Lakireddy Bali Reddy College of Engineering.
Built during the Cisco-AICTE Virtual Internship Program in Cybersecurity (Cisco Networking Academy, 2026).
