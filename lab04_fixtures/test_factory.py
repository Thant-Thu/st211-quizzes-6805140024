"""Factory fixtures return a function so each test builds its own data."""
import pytest

from lab02_effective_tests.bank import BankAccount


@pytest.fixture
def make_account():
    def _make(balance):
        return BankAccount(balance)

    return _make


def test_small_account(make_account):
    assert make_account(100).balance == 100


def test_large_account(make_account):
    assert make_account(5000).balance == 5000


def test_one_test_can_build_several_accounts(make_account):
    first = make_account(100)
    second = make_account(200)

    assert first.balance + second.balance == 300
