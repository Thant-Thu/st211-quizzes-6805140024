"""Data-driven tests: cases live in files, the test logic never changes.

Parameter lists are built at collection time, before any test runs.
"""
import pytest

from lab05_parameterized.data_loaders import load_json_cases, load_login_cases
from lab05_parameterized.login import is_valid_login


@pytest.mark.parametrize(
    ("text", "expected"), load_json_cases("uppercase_cases.json")
)
def test_uppercase_from_json(text, expected):
    assert text.upper() == expected


@pytest.mark.parametrize(
    ("username", "password", "expected"), load_login_cases("logins.csv")
)
def test_login_validation_from_csv(username, password, expected):
    assert is_valid_login(username, password) is expected


def test_csv_flag_must_be_true_or_false():
    from lab05_parameterized.data_loaders import _to_bool

    with pytest.raises(ValueError, match="Expected 'True' or 'False'"):
        _to_bool("yes")
