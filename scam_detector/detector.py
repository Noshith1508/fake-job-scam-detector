"""
Fake Job / Internship Scam Detector
-------------------------------------
Core rule-based analysis engine. Each detector function scans the job
posting text for one category of red flag and returns a (points, reason)
tuple if triggered, or None if not triggered.

Author: Noshith
"""

import re

# ---------------------------------------------------------------------------
# Individual red-flag detectors
# Each returns (score, reason_string) if triggered, else None.
# ---------------------------------------------------------------------------

def check_payment_request(text):
    keywords = [
        "registration fee", "security deposit", "processing fee",
        "refundable deposit", "token amount", "advance payment",
        "pay rs", "pay inr", "pay ₹", "kit fee", "training fee",
        "activation fee", "one time payment", "convenience fee"
    ]
    lower = text.lower()
    hits = [k for k in keywords if k in lower]
    if hits:
        return (35, f"Requests payment/fee from applicant (found: '{hits[0]}')")
    return None


def check_personal_info_request(text):
    keywords = [
        "aadhaar", "aadhar", "pan card", "bank account number",
        "cvv", "otp", "debit card", "credit card number",
        "net banking password", "atm pin"
    ]
    lower = text.lower()
    hits = [k for k in keywords if re.search(r"\b" + re.escape(k) + r"\b", lower)]
    if hits:
        return (30, f"Asks for sensitive personal/financial info upfront (found: '{hits[0]}')")
    return None


def check_contact_channel(text):
    lower = text.lower()
    has_whatsapp_only = bool(re.search(r"whatsapp\s*(only|number)?", lower))
    free_domains = ("gmail.com", "yahoo.com", "hotmail.com", "outlook.com", "rediffmail.com")
    domains = re.findall(r"[\w.+-]+@((?:[\w-]+\.)+[a-z]{2,})", lower)
    has_official_email = any(d not in free_domains for d in domains)
    has_phone = bool(re.search(r"(\+91[\-\s]?)?[6-9]\d{9}", text))

    if has_whatsapp_only and not has_official_email:
        return (20, "Contact is WhatsApp-only, no official company email provided")
    if has_phone and not has_official_email:
        return (10, "Only a personal phone number given, no official email domain found")
    return None


def check_free_email_domain(text):
    free_domains = ["gmail.com", "yahoo.com", "hotmail.com", "outlook.com", "rediffmail.com"]
    emails = re.findall(r"[\w.+-]+@((?:[\w-]+\.)+[a-z]{2,})", text.lower())
    for domain in emails:
        if domain in free_domains:
            return (20, f"Recruiter is using a free email domain ('{domain}') instead of a company domain")
    return None


def check_urgency_language(text):
    keywords = [
        "apply within", "limited seats", "hurry", "offer expires",
        "immediate joining", "act now", "only today", "few hours left",
        "urgent hiring", "confirm within"
    ]
    lower = text.lower()
    hits = [k for k in keywords if k in lower]
    if hits:
        return (15, f"Uses urgency/pressure language (found: '{hits[0]}')")
    return None


def check_unrealistic_salary(text):
    # Look for currency figures like ₹50,000 or Rs. 40000 or 50k
    matches = re.findall(r"(?:₹|rs\.?|inr)\s?([\d,]{4,7})", text.lower())
    lower = text.lower()
    is_fresher_or_intern = "fresher" in lower or "intern" in lower or "no experience" in lower
    for m in matches:
        try:
            value = int(m.replace(",", ""))
        except ValueError:
            continue
        if is_fresher_or_intern and value >= 50000:
            return (25, f"Unusually high salary (₹{value:,}) offered for a fresher/intern role")
    return None


def check_grammar_quality(text):
    issues = 0
    if re.search(r"!!!+", text):
        issues += 1
    if re.search(r"\s{3,}", text):
        issues += 1
    # crude repeated-word check
    words = re.findall(r"\b(\w+)\s+\1\b", text.lower())
    if words:
        issues += 1
    if issues >= 2:
        return (10, "Multiple grammar/formatting anomalies typical of scam templates")
    return None


def check_no_verifiable_presence(text):
    lower = text.lower()
    has_url = bool(re.search(r"https?://|www\.", lower))
    has_linkedin = "linkedin.com" in lower
    if not has_url and not has_linkedin:
        return (15, "No company website or LinkedIn page mentioned for verification")
    return None


def check_vague_role(text):
    lower = text.lower()
    vague_terms = ["data entry", "work from home", "earn daily", "no interview required", "no skills required"]
    hits = [t for t in vague_terms if t in lower]
    if hits:
        return (10, f"Vague or too-easy role description (found: '{hits[0]}')")
    return None


# ---------------------------------------------------------------------------
# Scoring engine
# ---------------------------------------------------------------------------

ALL_CHECKS = [
    check_payment_request,
    check_personal_info_request,
    check_contact_channel,
    check_free_email_domain,
    check_urgency_language,
    check_unrealistic_salary,
    check_grammar_quality,
    check_no_verifiable_presence,
    check_vague_role,
]


def analyze_posting(text):
    """
    Runs all detectors against the given job posting text.
    Returns a dict with total score, risk level, and list of triggered reasons.
    """
    if not text or not text.strip():
        return {
            "score": 0,
            "risk_level": "Unknown",
            "reasons": [],
            "message": "No text provided to analyze."
        }

    total_score = 0
    reasons = []

    for check in ALL_CHECKS:
        result = check(text)
        if result:
            points, reason = result
            total_score += points
            reasons.append({"points": points, "reason": reason})

    total_score = min(total_score, 100)  # cap at 100

    if total_score >= 50:
        risk_level = "High Risk"
        message = "Strong scam indicators detected. Avoid engaging further and do not make any payment."
    elif total_score >= 20:
        risk_level = "Medium Risk"
        message = "Some suspicious signs found. Verify the company independently before proceeding."
    else:
        risk_level = "Low Risk"
        message = "No major red flags detected, but always verify independently before sharing personal data."

    return {
        "score": total_score,
        "risk_level": risk_level,
        "reasons": reasons,
        "message": message
    }


if __name__ == "__main__":
    # quick manual test
    sample_scam = """
    Urgent Hiring!! Work from home data entry job, earn daily 5000 rs.
    No interview required. Contact us on WhatsApp only: 9876543210.
    Pay Rs. 500 registration fee to confirm your seat. Offer expires today!!!
    Salary: 60000 for freshers.
    """
    result = analyze_posting(sample_scam)
    print(result)
