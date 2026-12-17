"""Synthetic vendor history used to seed the Hindsight memory bank.

All vendors, dates and amounts are fictional.
"""

VENDORS = [
    {
        "name": "Acme Cloud",
        "category": "Cloud hosting",
        "events": [
            "2026-03-31: Acme Cloud missed its MFA remediation deadline after a critical audit finding.",
            "2026-06-12: Acme Cloud was granted a second extension and promised MFA enforcement by September. It was not delivered.",
            "2026-07-20: Acme Cloud SOC 2 Type II report showed 2 exceptions in quarterly access reviews.",
            "2026-08-18: Acme Cloud changed its bank details once. Analyst verified by phone call and approved.",
        ],
    },
    {
        "name": "Northwind Payroll Services",
        "category": "Payroll processing",
        "events": [
            "2026-02-10: Northwind Payroll Services has a clean SOC 2 Type II report and a current ISO 27001 certificate.",
            "2026-05-14: Northwind Payroll Services completed its annual questionnaire with all answers consistent with prior years.",
            "2026-09-01: Northwind Payroll Services invoices about $12,000 monthly on net-30 terms. Analyst approved every invoice with no discrepancies.",
        ],
    },
    {
        "name": "Globex Logistics",
        "category": "Freight and logistics",
        "events": [
            "2026-05-04: Globex Logistics has an open critical finding on subcontractor oversight, still not remediated.",
            "2026-08-02: Globex Logistics asked for a third deadline extension on the subcontractor finding.",
            "2026-10-09: Globex Logistics received a bank detail change request from a lookalike email domain (globex-logistics.co). Analyst REJECTED it as suspected vendor impersonation.",
        ],
    },
    {
        "name": "Initech Analytics",
        "category": "Data analytics software",
        "events": [
            "2026-04-15: Initech Analytics penetration test found 3 high findings. All were fixed, but 6 weeks late.",
            "2026-07-30: Initech Analytics renewed its ISO 27001 certificate with no major nonconformities.",
            "2026-09-28: Initech Analytics invoices spike near quarter end. A $40,000 invoice was approved after verification with the vendor contact.",
        ],
    },
    {
        "name": "Umbrella Data Labs",
        "category": "Research data services",
        "events": [
            "2026-07-02: Umbrella Data Labs has no SOC 2 report. Its security questionnaire answers were inconsistent between two submissions.",
            "2026-09-15: Umbrella Data Labs promised to complete a SOC 2 readiness assessment by November. No evidence provided.",
            "2026-11-14: Umbrella Data Labs went through an ownership change and has not notified us of updated contacts.",
        ],
    },
    {
        "name": "Stark Facilities",
        "category": "Physical facilities",
        "events": [
            "2026-03-03: Stark Facilities provides physical facilities services only, with no access to systems or data. Low inherent risk.",
            "2026-07-22: Stark Facilities submitted a duplicate invoice, which was flagged and refunded.",
        ],
    },
    {
        "name": "Wayne Secure Storage",
        "category": "Data storage and backup",
        "events": [
            "2026-02-20: Wayne Secure Storage holds encrypted backups of customer data. SOC 2 Type II clean.",
            "2026-06-03: Wayne Secure Storage notified us of a security incident 9 days after discovery. Contract requires notice within 72 hours.",
            "2026-06-25: Wayne Secure Storage delivered a root cause report and committed to a 24-hour incident notification process.",
            "2026-10-11: Wayne Secure Storage passed a tabletop incident drill with notification in under 12 hours.",
        ],
    },
    {
        "name": "Hooli Payments",
        "category": "Payment processing",
        "events": [
            "2026-01-28: Hooli Payments had 4 open medium findings after its annual assessment.",
            "2026-04-30: Hooli Payments closed only 1 of the 4 findings by the committed date and asked for more time.",
            "2026-08-14: Hooli Payments again missed a remediation date, now on 2 findings, citing staffing changes.",
            "2026-11-05: Hooli Payments requested an urgent $62,000 settlement outside its normal payment schedule.",
        ],
    },
    {
        "name": "Pied Piper Compression",
        "category": "SaaS data tools",
        "events": [
            "2026-03-18: Pied Piper Compression is a small SaaS vendor with no dedicated security staff. Questionnaire answers were thin but consistent.",
            "2026-08-09: Pied Piper Compression delivered a first penetration test with 1 high finding, fixed within 10 days.",
            "2026-11-21: Pied Piper Compression announced a new subprocessor in another country without prior notice.",
        ],
    },
    {
        "name": "Soylent Catering",
        "category": "Catering and food services",
        "events": [
            "2026-02-05: Soylent Catering has no access to systems or data. Low inherent risk.",
            "2026-05-19: Soylent Catering submitted the same $3,200 invoice twice. Duplicate was caught and credited.",
            "2026-09-23: Soylent Catering submitted another duplicate invoice for $2,850. Analyst asked finance to add a duplicate check.",
        ],
    },
    {
        "name": "Wonka Packaging",
        "category": "Packaging supplier",
        "events": [
            "2026-03-27: Wonka Packaging has stable supplier financials and a clean quality audit.",
            "2026-07-08: Wonka Packaging requested a bank detail change by email. Analyst called the known contact number and verified it. Approved.",
            "2026-10-30: Wonka Packaging invoices are consistent at about $18,000 per month.",
        ],
    },
    {
        "name": "Cyberdyne Robotics Support",
        "category": "Managed IT services",
        "events": [
            "2026-01-15: Cyberdyne Robotics Support has privileged admin access to our network as a managed IT provider.",
            "2026-05-27: Cyberdyne Robotics Support failed to remove access for 3 departed engineers within the required 24 hours.",
            "2026-08-20: Cyberdyne Robotics Support repeated the access removal failure for 2 engineers. Analyst escalated to the vendor's account director.",
            "2026-11-10: Cyberdyne Robotics Support committed to automated deprovisioning by January 2027.",
        ],
    },
    {
        "name": "Oscorp Biotech Labs",
        "category": "Research data",
        "events": [
            "2026-04-02: Oscorp Biotech Labs handles sensitive research data under a data processing agreement.",
            "2026-06-17: Oscorp Biotech Labs reported lost laptops containing encrypted data. Encryption verified, no data exposure.",
            "2026-10-22: Oscorp Biotech Labs ISO 27001 certificate expires in January 2027. Renewal audit not yet scheduled.",
        ],
    },
    {
        "name": "Massive Dynamic Consulting",
        "category": "Management consulting",
        "events": [
            "2026-03-11: Massive Dynamic Consulting consultants use their own laptops with access to our shared drives.",
            "2026-07-14: Massive Dynamic Consulting could not show endpoint encryption evidence for contractor laptops.",
            "2026-09-30: Massive Dynamic Consulting provided encryption evidence for 70 percent of laptops. Remaining 30 percent still open.",
        ],
    },
    {
        "name": "Tyrell Identity Services",
        "category": "Identity and access management",
        "events": [
            "2026-02-24: Tyrell Identity Services runs our single sign-on. A failure here affects every system.",
            "2026-06-09: Tyrell Identity Services had a 5-hour outage. Post-incident report was thorough and delivered in 3 days.",
            "2026-09-12: Tyrell Identity Services signing certificate expired unexpectedly for 40 minutes, causing login failures.",
            "2026-12-02: Tyrell Identity Services asked to change the invoicing bank account effective immediately.",
        ],
    },
    {
        "name": "Vandelay Import Export",
        "category": "Import and export brokerage",
        "events": [
            "2026-04-21: Vandelay Import Export has a history of last-minute urgent payment requests near month end.",
            "2026-07-31: Vandelay Import Export sent a bank detail change request from a free email address. Analyst REJECTED it pending call-back verification.",
            "2026-09-18: Vandelay Import Export confirmed by phone that the July request was not from them. It was a phishing attempt.",
            "2026-11-26: Vandelay Import Export emailed another urgent payment request for $27,500 with different bank details.",
        ],
    },
    {
        "name": "Dunder Print Services",
        "category": "Printing and mail",
        "events": [
            "2026-03-06: Dunder Print Services prints customer statements and handles personal data in transit.",
            "2026-06-24: Dunder Print Services submitted a duplicate invoice for $5,400. Flagged and refunded.",
            "2026-10-07: Dunder Print Services misrouted one batch of 120 statements. Incident was reported within 24 hours and contained.",
        ],
    },
    {
        "name": "Bluth Property Management",
        "category": "Facilities and leasing",
        "events": [
            "2026-01-30: Bluth Property Management manages building access badges for our offices.",
            "2026-05-12: Bluth Property Management had 14 active badges belonging to people who no longer work with us.",
            "2026-08-27: Bluth Property Management removed all stale badges and now sends monthly reconciliation reports.",
        ],
    },
    {
        "name": "Gringotts Treasury Services",
        "category": "Banking and custody",
        "events": [
            "2026-02-16: Gringotts Treasury Services holds customer funds. It has an unqualified SOC 1 and SOC 2 Type II.",
            "2026-06-30: Gringotts Treasury Services passed our annual onsite assessment with zero findings.",
            "2026-10-15: Gringotts Treasury Services notified us 30 days in advance of a planned bank account migration, with signed letters on letterhead.",
        ],
    },
    {
        "name": "Monarch Legal Partners",
        "category": "Legal services",
        "events": [
            "2026-04-09: Monarch Legal Partners receives confidential contracts and litigation documents.",
            "2026-07-02: Monarch Legal Partners uses email for sending sensitive documents and has no secure portal.",
            "2026-10-19: Monarch Legal Partners agreed to move to a secure client portal by Q1 2027.",
        ],
    },
    {
        "name": "Aperture Testing Co",
        "category": "Software QA and testing",
        "events": [
            "2026-03-25: Aperture Testing Co uses production-like test data supplied by us.",
            "2026-06-18: Aperture Testing Co stored test data copies on an unapproved shared drive. Data was deleted and attested.",
            "2026-10-28: Aperture Testing Co was acquired by a private equity firm. New leadership has not yet confirmed security commitments.",
        ],
    },
    {
        "name": "Nakatomi Security Staffing",
        "category": "Security staffing",
        "events": [
            "2026-02-12: Nakatomi Security Staffing provides on-site guards with access to our data center floor.",
            "2026-05-29: Nakatomi Security Staffing could not produce background checks for 4 of 22 guards.",
            "2026-08-13: Nakatomi Security Staffing provided checks for 3 of the 4. One guard was removed from the contract.",
        ],
    },
    {
        "name": "Prestige Worldwide Marketing",
        "category": "Marketing agency",
        "events": [
            "2026-03-14: Prestige Worldwide Marketing handles customer email lists for campaigns.",
            "2026-07-25: Prestige Worldwide Marketing sent a campaign to an unsubscribed list segment. Complaint received.",
            "2026-11-18: Prestige Worldwide Marketing invoices are growing about 15 percent per quarter without a change in scope.",
        ],
    },
    {
        "name": "Sterling Cooper Analytics",
        "category": "Market research analytics",
        "events": [
            "2026-04-28: Sterling Cooper Analytics receives anonymized customer datasets for modeling.",
            "2026-08-05: Sterling Cooper Analytics could not demonstrate that datasets are re-identification safe.",
            "2026-11-12: Sterling Cooper Analytics completed a re-identification risk review. 2 medium findings remain open with a January 2027 target.",
        ],
    },
]

SCENARIOS = {
    "Bank detail change + urgent invoice": "Vendor emailed to change its bank account details and asks for urgent payment of a $48,000 invoice this week.",
    "Annual security reassessment": "It is time for the annual security reassessment. The vendor submitted a new questionnaire.",
    "Unusual invoice amount": "Vendor submitted an invoice for $95,000, which is much larger than usual.",
    "Remediation extension request": "Vendor is asking for another extension on an open remediation item.",
    "Ownership or subprocessor change": "Vendor informed us of a change in ownership or a new subprocessor.",
}
