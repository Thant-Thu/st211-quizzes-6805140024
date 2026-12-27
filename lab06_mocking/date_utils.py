import datetime


def get_year():
    return datetime.date.today().year


def report_name():
    return f"Report-{get_year()}"
