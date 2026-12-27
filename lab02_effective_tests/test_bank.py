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


# Every test below builds its own account, so the tests are independent:
# they pass alone, together and in any order.
def test_each_account_has_its_own_balance():
    first = BankAccount(100)
    second = BankAccount(100)

    first.deposit(50)

    assert first.balance == 150
    assert second.balance == 100


def test_withdraw_exact_balance_leaves_zero():
    account = BankAccount(100)

    assert account.withdraw(100) == 0


def test_deposit_negative_amount_raises_value_error():
    account = BankAccount(100)

    with pytest.raises(ValueError, match="Deposit must be positive"):
        account.deposit(-10)


def test_withdraw_more_than_balance_raises_value_error():
    account = BankAccount(100)

    with pytest.raises(ValueError, match="Insufficient funds"):
        account.withdraw(200)


def test_failed_withdraw_leaves_balance_unchanged():
    account = BankAccount(100)

    with pytest.raises(ValueError):
        account.withdraw(200)

    assert account.balance == 100
