"""Two tests reach 100% LINE coverage; branch coverage needs all four cases."""
import pytest

from lab07_coverage.access import check_access


@pytest.mark.parametrize(
    ("role", "active", "expected"),
    [
        ("admin", True, "granted"),
        ("admin", False, "denied"),
        ("user", True, "denied"),
        ("user", False, "denied"),
    ],
)
def test_access_decision_for_every_combination(role, active, expected):
    assert check_access(role, active) == expected
