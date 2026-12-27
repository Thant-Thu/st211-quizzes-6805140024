"""A parametrized fixture runs every test that uses it once per value."""
import pytest

DATABASES = ["sqlite", "postgres", "mysql"]


@pytest.fixture(params=DATABASES)
def database_type(request):
    return request.param


def test_database_type_is_supported(database_type):
    assert database_type in DATABASES


@pytest.fixture(params=["chrome", "firefox", "safari"])
def browser(request):
    name = request.param
    yield name  # setup and teardown happen once per browser


def test_browser_name_is_not_empty(browser):
    assert browser


def test_browser_name_is_lowercase(browser):
    assert browser == browser.lower()


def test_two_tests_times_three_browsers_make_six_runs(pytester):
    pytester.makepyfile(
        """
        import pytest

        @pytest.fixture(params=["chrome", "firefox", "safari"])
        def browser(request):
            return request.param

        def test_a(browser): pass
        def test_b(browser): pass
        """
    )

    pytester.runpytest().assert_outcomes(passed=6)
