"""Fixture scope controls how often setup runs.

Each test runs a tiny inner pytest session with --setup-show and counts how
many times the fixture was set up.
"""
import pytest

TEST_FILE = """
import pytest

@pytest.fixture(scope="{scope}")
def resource():
    return object()

def test_one(resource): pass
def test_two(resource): pass
def test_three(resource): pass
"""


def count_setups(pytester, scope):
    pytester.makepyfile(TEST_FILE.format(scope=scope))
    result = pytester.runpytest("--setup-show")
    result.assert_outcomes(passed=3)
    return len([line for line in result.outlines if "SETUP" in line and "resource" in line])


@pytest.mark.parametrize(
    ("scope", "expected_setups"),
    [("function", 3), ("module", 1), ("session", 1)],
)
def test_setup_runs_as_often_as_the_scope_allows(pytester, scope, expected_setups):
    assert count_setups(pytester, scope) == expected_setups


def test_module_scope_shares_state_between_tests(pytester):
    pytester.makepyfile(
        """
        import pytest

        @pytest.fixture(scope="module")
        def shared_list():
            return []

        def test_first_adds_an_item(shared_list):
            shared_list.append("item")

        def test_second_sees_that_item(shared_list):
            assert shared_list == ["item"]
        """
    )

    result = pytester.runpytest()

    result.assert_outcomes(passed=2)
