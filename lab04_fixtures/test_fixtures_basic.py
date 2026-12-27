"""A fixture defines setup once and hands it to every test that asks."""
import pytest

from lab02_effective_tests.bank import BankAccount


@pytest.fixture
def account():
    return BankAccount(100)


def test_deposit_uses_the_fixture(account):
    account.deposit(50)

    assert account.balance == 150


def test_withdraw_uses_a_fresh_fixture(account):
    # The deposit in the other test does not leak: each test gets a new account.
    account.withdraw(30)

    assert account.balance == 70
