from lab07_coverage.utils import process


def test_process_doubles_its_input():
    assert process(21) == 42
