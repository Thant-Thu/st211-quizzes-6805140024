def test_user_count(sample_users):
    assert len(sample_users) == 3


def test_first_user_is_admin(sample_users):
    first_user, *_ = sample_users
    assert first_user["role"] == "admin"


def test_funded_account_can_withdraw(funded_account):
    starting_balance = funded_account.balance
    withdrawal = 500
    funded_account.withdraw(withdrawal)
    assert funded_account.balance == starting_balance - withdrawal
    assert funded_account.balance == 500
