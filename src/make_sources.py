import csv
from pathlib import Path

RAW = Path("data/raw")
CSV_PATH = Path("data/sources.csv")
FIELDS = ["doc_id", "title", "publisher", "url", "date_accessed", "doc_date"]

HDFC_TERMS = "https://www.hdfc.bank.in/terms-and-conditions"
SBI_SAV = "https://sbi.bank.in/web/customer-care/general-terms-and-conditions-of-service/savings-bank-account"

# doc_id: (title, publisher, url, doc_date)
META = {
    "hdfc_general_terms": ("General Terms and Conditions for Accounts", "HDFC Bank", HDFC_TERMS, "unknown"),
    "hdfc_savings_terms": ("Savings Account Terms and Conditions", "HDFC Bank", HDFC_TERMS, "unknown"),
    "hdfc_credit_card_mitc": ("Credit Card Key Fact Statement and MITC", "HDFC Bank", "", "2026-11-26"),
    "hdfc_internet_banking_terms": ("Internet Banking Terms and Conditions", "HDFC Bank", "", "unknown"),
    "hdfc_savings_fee_schedule": ("Service Charges and Fees for Savings and Salary Accounts", "HDFC Bank", "", "2026-05"),
    "sbi_savings_terms": ("Savings Bank Account Terms", "State Bank of India", SBI_SAV, "unknown"),
    "sbi_internet_banking_terms": ("Internet Banking (OnlineSBI) Terms and Conditions", "State Bank of India", "", "unknown"),
    "sbi_credit_card_mitc": ("Credit Card Terms and Conditions (MITC)", "State Bank of India", "", "2026-12-04"),
    "sbi_savings_fee_schedule": ("Schedule of Service Charges for Savings Accounts (UNVERIFIED SUMMARY)", "unverified source", "", "2026-10 (claimed)"),
    "rbi_customer_protection_circular_2017": ("Limiting Liability of Customers in Unauthorised Electronic Banking Transactions", "Reserve Bank of India", "", "2017-07-06"),
    "rbi_ombudsman_scheme_2026": ("Reserve Bank - Integrated Ombudsman Scheme, 2026", "Reserve Bank of India", "", "2026-07-01 (in force)"),
    "rbi_ombudsman_scheme_2026_faqs": ("FAQs on the Integrated Ombudsman Scheme, 2026", "Reserve Bank of India", "", "unknown"),
    "rbi_credit_debit_issuance_conduct": ("Credit Cards and Debit Cards: Issuance and Conduct Directions, 2025", "Reserve Bank of India", "", "2026-10-01 (updated)"),
}

existing = {}
if CSV_PATH.exists():
    with open(CSV_PATH, newline="") as f:
        for row in csv.DictReader(f):
            existing[row["doc_id"]] = row

rows = []
for pdf in sorted(RAW.glob("*.pdf")):
    doc_id = pdf.stem
    title, publisher, url, doc_date = META.get(doc_id, ("", "", "", ""))
    row = {"doc_id": doc_id, "title": title, "publisher": publisher,
           "url": url, "date_accessed": "2026-12-06", "doc_date": doc_date}
    for key, value in existing.get(doc_id, {}).items():
        if value and key in row:
            row[key] = value
    rows.append(row)

with open(CSV_PATH, "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=FIELDS)
    writer.writeheader()
    writer.writerows(rows)

missing = [r["doc_id"] for r in rows if not r["url"]]
print(f"Wrote {len(rows)} rows.")
print("Still need a URL:", ", ".join(missing) if missing else "none")
