"""Positive tests (valid input works) and negative tests (invalid is rejected)."""
import pytest

from lab02_effective_tests.validators import validate_age, validate_email


# ---- Positive tests: the happy path ---------------------------------------
def test_valid_email_is_accepted():
    assert validate_email("student@siam.ac.th") is True


def test_valid_email_with_subdomain_is_accepted():
    assert validate_email("user@mail.example.com") is True


def test_typical_age_is_accepted():
    assert validate_age(25) is True


def test_boundary_ages_are_accepted():
    assert validate_age(0) is True
    assert validate_age(150) is True


# ---- Negative tests: bad input must be rejected ---------------------------
def test_email_without_at_sign_is_rejected():
    with pytest.raises(ValueError):
        validate_email("notanemail.com")


def test_email_without_domain_is_rejected():
    with pytest.raises(ValueError):
        validate_email("user@")


def test_negative_age_is_rejected():
    with pytest.raises(ValueError):
        validate_age(-5)


def test_age_above_maximum_is_rejected():
    with pytest.raises(ValueError):
        validate_age(151)


def test_age_given_as_string_raises_type_error():
    with pytest.raises(TypeError):
        validate_age("twenty")


def test_age_given_as_boolean_raises_type_error():
    with pytest.raises(TypeError):
        validate_age(True)
