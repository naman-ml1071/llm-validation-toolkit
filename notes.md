
## Extraction (2026-12-12)
- pypdf read hidden/overflow text from sbi_credit_card_mitc (2.4M chars for 60 pages). Switched to PyMuPDF for all PDFs: now 80k chars.
- clean() converts literal backslash-n to newlines, replaces backtick with "Rs.", collapses spaces and blank lines.
- Clean: RBI circulars/schemes, HDFC and SBI terms, SBI internet banking, SBI MITC (after fix).
- Messy: hdfc_savings_fee_schedule (table cells fragmented), KYC tables in hdfc_savings_terms pages 6-8, SBI MITC fee table pages 2-3 (card names separated from fees).
- sbi_savings_fee_schedule: unverified source, excluded from gold set.
- hdfc_credit_card_mitc re-downloaded, version dated 2026-12-07.
