"""skip never runs a test; skipif skips only when its condition is true."""
import os

import pytest


@pytest.mark.skip(reason="Feature not implemented yet")
def test_future_feature():
    raise AssertionError("This body is never executed")


@pytest.mark.skipif(os.name != "posix", reason="Needs a POSIX operating system")
def test_posix_root_directory_exists():
    assert os.path.isdir("/")


@pytest.mark.skipif(not os.path.exists("/etc/hosts"), reason="No hosts file")
def test_hosts_file_is_a_file():
    assert os.path.isfile("/etc/hosts")
