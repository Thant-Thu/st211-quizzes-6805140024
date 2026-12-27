"""Keep the clock in a separate function so report names can be tested."""
from datetime import date


def get_year():
    today = date.today()
    return today.year


def report_name():
    year = get_year()
    return "Report-{}".format(year)
