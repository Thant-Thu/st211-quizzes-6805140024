"""One behaviour per test, each following Arrange-Act-Assert."""
import pytest

from lab02_effective_tests.bank import BankAccount


def test_deposit_increases_balance():
    account = BankAccount(balance=100)

    new_balance = account.deposit(50)

    assert new_balance == 150


def test_withdraw_decreases_balance():
    account = BankAccount(balance=100)

    new_balance = account.withdraw(30)

    assert new_balance == 70
