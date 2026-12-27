"""Controlling time makes a test repeatable in any year."""
from unittest.mock import patch

from lab06_mocking.date_utils import report_name


@patch("lab06_mocking.date_utils.get_year")
def test_report_name_uses_the_mocked_year(mock_year):
    mock_year.return_value = 2030

    assert report_name() == "Report-2030"


def test_report_name_matches_the_real_year_when_not_patched():
    import datetime

    assert report_name() == f"Report-{datetime.date.today().year}"
