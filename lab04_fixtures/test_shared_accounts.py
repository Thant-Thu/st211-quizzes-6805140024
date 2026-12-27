def test_empty_account_starts_at_zero(empty_account):
    opening_balance = empty_account.balance
    assert opening_balance == 0


def test_funded_account_has_money(funded_account):
    expected_balance = 1000
    assert funded_account.balance == expected_balance
