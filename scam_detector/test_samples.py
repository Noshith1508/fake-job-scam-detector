from detector import analyze_posting

samples = [
("1. Genuine corporate internship", """Software Engineering Intern - Summer 2026
Infosys is hiring interns for its Hyderabad campus. Stipend: as per company norms. Eligibility: B.Tech 3rd/4th year, CSE/IT.
Apply at https://www.infosys.com/careers and shortlisted candidates will be contacted from careers@infosys.com after a technical interview."""),

("2. Genuine startup internship", """Marketing Intern at BrightLeaf Technologies
Duration: 3 months. Stipend: Rs. 8,000 per month. You will assist the marketing team with social media and content. Interview rounds will be conducted over Google Meet.
Send your resume to hr@brightleaf.in. Company website: https://www.brightleaf.in and LinkedIn: linkedin.com/company/brightleaf"""),

("3. Slightly suspicious - no verification info", """Content Writer needed for our growing company. Good communication skills required. Salary: Rs. 15,000 per month. Send your resume to us and we will get back to you soon."""),

("4. Free email domain recruiter", """Hiring Python Developer Intern at TechNova Solutions.
Stipend Rs. 10,000 per month. Interview next week.
Please send your resume to technova.hr@gmail.com. Visit https://www.technovasolutions.in for more details."""),

("5. Urgency + vague role", """Urgent hiring! Work from home opportunity for freshers. Limited seats available, apply within 24 hours.
Contact: hr@quickjobs.in. Website: www.quickjobs.in"""),

("6. Too-high salary for fresher", """Hiring freshers for Business Development Executive. No experience needed.
Salary: Rs. 60,000 per month plus incentives. Send resume to careers@growthhub.in. Website: https://growthhub.in"""),

("7. Fee request from a real-looking company", """Amazon Internship Program 2026 - Selected candidates must pay a refundable deposit of Rs. 2000 to confirm the offer.
Send your CV to amazon.hr@gmail.com. Visit https://www.amazon.jobs for more information."""),

("8. Personal info + WhatsApp only", """Google Work From Home Data Entry Job. Simple typing work, no interview required.
To register, send your Aadhaar and bank account number on WhatsApp only: 9876543210. Earn daily payment."""),

("9. Classic WhatsApp job scam", """Urgent Hiring!! Part time work from home, earn daily 5000 rs. No skills required, just mobile needed.
Contact us on WhatsApp only: 9123456780. Pay Rs. 500 registration fee to confirm your seat. Offer expires today!!!"""),

("10. Extreme scam - everything wrong", """URGENT HIRING!!! Work from home data entry job for freshers!!!   Salary Rs. 75,000 per month, no interview required, no skills required.
Immediate joining. Only today, limited seats. Pay Rs. 1000 registration fee and processing fee. Send your Aadhaar, PAN card, bank account number and OTP on WhatsApp only: 9988776655.
Also mail hr.jobs2026@gmail.com. Hurry hurry up!!!"""),
]

for title, text in samples:
    r = analyze_posting(text)
    print(f"\n=== {title} -> {r['score']}/100 ({r['risk_level']})")
    for x in r['reasons']:
        print(f"   +{x['points']}: {x['reason']}")
