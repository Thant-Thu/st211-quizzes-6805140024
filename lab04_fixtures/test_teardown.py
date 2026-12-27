"""Code after yield is teardown. It runs even when the test fails."""
import pytest


@pytest.fixture
def data_file(tmp_path):
    path = tmp_path / "test_data.txt"
    path.write_text("test content")  # setup
    yield path                       # hand the file to the test
    path.unlink()                    # teardown


def test_file_exists_during_the_test(data_file):
    assert data_file.exists()


def test_file_has_the_expected_content(data_file):
    assert data_file.read_text() == "test content"


class FakeDatabase:
    def __init__(self):
        self.connected = False

    def connect(self):
        self.connected = True

    def disconnect(self):
        self.connected = False


@pytest.fixture
def database():
    db = FakeDatabase()
    db.connect()   # setup
    yield db
    db.disconnect()  # teardown


def test_database_is_connected_inside_the_test(database):
    assert database.connected is True


def test_teardown_runs_even_when_the_test_fails(pytester):
    pytester.makepyfile(
        """
        import pytest

        events = []

        @pytest.fixture
        def resource():
            events.append("setup")
            yield
            events.append("teardown")

        def test_fails(resource):
            assert False

        def test_teardown_happened_after_the_failure():
            assert events == ["setup", "teardown"]
        """
    )

    result = pytester.runpytest()

    result.assert_outcomes(passed=1, failed=1)
