"""Project-wide pytest configuration.

The ``pytester`` plugin lets a test run another small pytest session and
inspect its output. Lab 4 uses it to prove how fixture scopes behave.
"""

pytest_plugins = ["pytester"]
