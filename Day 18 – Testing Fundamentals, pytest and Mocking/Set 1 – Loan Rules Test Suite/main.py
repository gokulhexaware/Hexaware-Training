from dataclasses import dataclass
@dataclass
class Applicant:
    name: str
    age: int
    monthly_income: float
    monthly_emi: float
    credit_score: int
    employment_type: str
    existing_loans: int
def validate_applicant(applicant):
    if applicant.age < 0:
        raise ValueError("Age cannot be negative")
    if applicant.monthly_income <= 0:
        raise ValueError("Monthly income must be positive")
    if applicant.monthly_emi < 0:
        raise ValueError("Monthly EMI cannot be negative")
    if not 300 <= applicant.credit_score <= 850:
        raise ValueError("Credit score must be between 300 and 850")
    if applicant.existing_loans < 0:
        raise ValueError("Existing loans cannot be negative")
def get_credit_details(applicant):
    return {
        "credit_score": applicant.credit_score,
        "credit_status": "Good" if applicant.credit_score >= 650 else "Low"
    }
def evaluate_applicant(applicant):
    validate_applicant(applicant)
    reasons = []
    if not 21 <= applicant.age <= 60:
        reasons.append("Age must be between 21 and 60")
    if applicant.monthly_emi / applicant.monthly_income > 0.40:
        reasons.append("EMI ratio exceeds 40%")
    if applicant.credit_score < 650:
        reasons.append("Credit score must be at least 650")
    if applicant.employment_type not in ("Salaried", "Self-Employed"):
        reasons.append("Employment type is not eligible")
    if applicant.existing_loans > 2:
        reasons.append("Existing loans must not exceed 2")
    return {
        "applicant": applicant.name,
        "status": "REJECTED" if reasons else "APPROVED",
        "reasons": reasons
    }
def process_applicants(applicants):
    return [evaluate_applicant(applicant) for applicant in applicants]
