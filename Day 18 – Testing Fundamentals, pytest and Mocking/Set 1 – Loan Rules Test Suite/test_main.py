import sys
import pytest
from main import Applicant, validate_applicant, get_credit_details, evaluate_applicant, process_applicants
@pytest.fixture(scope="module")
def applicant_data():
    return {
        "name": "Arun",
        "age": 30,
        "monthly_income": 50000,
        "monthly_emi": 15000,
        "credit_score": 750,
        "employment_type": "Salaried",
        "existing_loans": 1
    }
@pytest.fixture(scope="function")
def applicant(applicant_data):
    return Applicant(**applicant_data)
@pytest.mark.smoke
def test_valid_applicant_is_approved(applicant):
    result = evaluate_applicant(applicant)
    assert result["status"] == "APPROVED"
    assert result["reasons"] == []
@pytest.mark.regression
def test_age_below_limit_is_rejected(applicant):
    applicant.age = 20
    result = evaluate_applicant(applicant)
    assert result["status"] == "REJECTED"
    assert "Age must be between 21 and 60" in result["reasons"]
@pytest.mark.regression
@pytest.mark.parametrize("age", [21, 60])
def test_age_boundaries_are_approved(applicant, age):
    applicant.age = age
    assert evaluate_applicant(applicant)["status"] == "APPROVED"
@pytest.mark.regression
def test_age_above_limit_is_rejected(applicant):
    applicant.age = 61
    assert evaluate_applicant(applicant)["status"] == "REJECTED"
@pytest.mark.regression
def test_emi_within_limit_is_approved(applicant):
    applicant.monthly_emi = 20000
    assert evaluate_applicant(applicant)["status"] == "APPROVED"
@pytest.mark.regression
def test_emi_above_limit_is_rejected(applicant):
    applicant.monthly_emi = 22500
    result = evaluate_applicant(applicant)
    assert result["status"] == "REJECTED"
    assert "EMI ratio exceeds 40%" in result["reasons"]
@pytest.mark.regression
def test_emi_exactly_at_limit_is_approved(applicant):
    applicant.monthly_emi = 20000
    assert evaluate_applicant(applicant)["status"] == "APPROVED"
@pytest.mark.regression
@pytest.mark.parametrize("score,expected", [
    (300, "REJECTED"),
    (649, "REJECTED"),
    (650, "APPROVED"),
    (699, "APPROVED"),
    (750, "APPROVED"),
    (850, "APPROVED")
])
def test_credit_score_bands(applicant, score, expected):
    applicant.credit_score = score
    assert evaluate_applicant(applicant)["status"] == expected
@pytest.mark.regression
@pytest.mark.parametrize("employment", ["Salaried", "Self-Employed"])
def test_valid_employment_types(applicant, employment):
    applicant.employment_type = employment
    assert evaluate_applicant(applicant)["status"] == "APPROVED"
@pytest.mark.regression
def test_invalid_employment_type_is_rejected(applicant):
    applicant.employment_type = "Unemployed"
    result = evaluate_applicant(applicant)
    assert result["status"] == "REJECTED"
    assert "Employment type is not eligible" in result["reasons"]
@pytest.mark.regression
def test_two_existing_loans_are_allowed(applicant):
    applicant.existing_loans = 2
    assert evaluate_applicant(applicant)["status"] == "APPROVED"
@pytest.mark.regression
def test_more_than_two_existing_loans_are_rejected(applicant):
    applicant.existing_loans = 3
    result = evaluate_applicant(applicant)
    assert result["status"] == "REJECTED"
    assert "Existing loans must not exceed 2" in result["reasons"]
@pytest.mark.regression
@pytest.mark.parametrize("field,value,message", [
    ("age", -1, "Age cannot be negative"),
    ("monthly_income", 0, "Monthly income must be positive"),
    ("monthly_emi", -1, "Monthly EMI cannot be negative"),
    ("credit_score", 299, "Credit score must be between 300 and 850"),
    ("credit_score", 851, "Credit score must be between 300 and 850"),
    ("existing_loans", -1, "Existing loans cannot be negative")
])
def test_invalid_input_raises_value_error(applicant, field, value, message):
    setattr(applicant, field, value)
    with pytest.raises(ValueError, match=message):
        evaluate_applicant(applicant)
@pytest.mark.smoke
def test_credit_details_are_returned(applicant):
    details = get_credit_details(applicant)
    assert details["credit_score"] == 750
    assert details["credit_status"] == "Good"
@pytest.mark.regression
def test_low_credit_details_are_returned(applicant):
    applicant.credit_score = 600
    details = get_credit_details(applicant)
    assert details["credit_status"] == "Low"
@pytest.mark.regression
def test_multiple_rejection_reasons_are_returned(applicant):
    applicant.age = 19
    applicant.credit_score = 600
    applicant.existing_loans = 4
    result = evaluate_applicant(applicant)
    assert result["status"] == "REJECTED"
    assert len(result["reasons"]) == 3
@pytest.mark.regression
def test_process_multiple_applicants(applicant, applicant_data):
    second = Applicant(**applicant_data)
    second.name = "Kumar"
    second.credit_score = 600
    results = process_applicants([applicant, second])
    assert len(results) == 2
    assert results[0]["status"] == "APPROVED"
    assert results[1]["status"] == "REJECTED"
@pytest.mark.skipif(sys.platform == "win32", reason="POSIX-only platform check")
def test_posix_platform_check():
    assert sys.platform != "win32"
