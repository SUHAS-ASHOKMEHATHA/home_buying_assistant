import pdfplumber
import re


def extract_loan_data(file_path):
    """
    Extract key loan information from PDF (FINAL CLEAN + ROBUST VERSION)
    """

    try:
        text = ""

        # ==============================
        # 📄 READ PDF
        # ==============================
        with pdfplumber.open(file_path) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n"

        print("\n===== RAW PDF TEXT =====\n")
        print(text)

        # ==============================
        # 🧹 CLEAN TEXT (FIXED PROPERLY)
        # ==============================

        # Remove currency symbols
        text = text.replace("₹", "").replace("$", "")

        # Fix OCR issue: remove 'n' ONLY before numbers (e.g., n35,000 → 35,000)
        text = re.sub(r"\bn(?=\d)", "", text)

        # Normalize whitespace
        text = re.sub(r"\s+", " ", text).strip()

        print("\n===== CLEANED TEXT =====\n")
        print(text)

        # ==============================
        # 🔍 EXTRACT VALUES (ROBUST REGEX)
        # ==============================

        loan_amount = extract_value(
            text,
            r"Loan\s*Amount[:\s]*([\d,]+)",
            value_type="int"
        )

        interest_rate = extract_value(
            text,
            r"Interest\s*Rate[:\s]*([\d.]+)",
            value_type="float"
        )

        monthly_payment = extract_value(
            text,
            r"(Monthly\s*(EMI|Payment))[:\s]*([\d,]+)",
            value_type="int",
            group_index=3
        )

        loan_term = extract_value(
            text,
            r"Loan\s*Term[:\s]*(\d+)",
            value_type="int"
        )

        return {
            "loan_amount": loan_amount,
            "interest_rate": interest_rate,
            "monthly_payment": monthly_payment,
            "loan_term": loan_term
        }

    except Exception as e:
        print("❌ PDF ERROR:", e)
        return {
            "loan_amount": None,
            "interest_rate": None,
            "monthly_payment": None,
            "loan_term": None
        }


def extract_value(text, pattern, value_type="float", group_index=1):
    """
    Extract values safely using regex with fallback
    """

    match = re.search(pattern, text, re.IGNORECASE)

    if not match:
        print("❌ Not found:", pattern)
        return None

    try:
        value = match.group(group_index)

        # Remove commas
        value = value.replace(",", "")

        if value_type == "int":
            return int(float(value))
        return float(value)

    except Exception as e:
        print("❌ VALUE ERROR:", e)
        return None