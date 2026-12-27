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


@pytest.fixture
def make_user():
    created = []

    def _make(name, role="user"):
        user = {"name": name, "role": role, "active": True}
        created.append(user)
        return user

    _make.created = created
    yield _make
    created.clear()  # teardown: forget everything this test created


def test_factory_uses_a_default_role(make_user):
    assert make_user("Alice")["role"] == "user"


def test_factory_accepts_a_custom_role(make_user):
    assert make_user("Bob", role="admin")["role"] == "admin"


def test_factory_tracks_what_it_created(make_user):
    make_user("Alice")
    make_user("Bob")

    assert len(make_user.created) == 2
