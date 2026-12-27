"""Function-scoped fixtures give each test fresh, independent data."""
import pytest

from lab02_effective_tests.bank import BankAccount


@pytest.fixture
def empty_account():
    return BankAccount()


@pytest.fixture
def funded_account():
    opening_balance = 1000
    return BankAccount(balance=opening_balance)


@pytest.fixture
def sample_users():
    profiles = [("Alice", "admin"), ("Bob", "user"), ("Carol", "user")]
    return [
        {"id": index, "name": name, "role": role}
        for index, (name, role) in enumerate(profiles, start=1)
    ]
