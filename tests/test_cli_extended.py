"""Tests for extended CLI functionality."""

import json
from unittest.mock import patch

import pytest

from kaktekus_ip.cli import main


def run_cli(*args):
    with patch("sys.argv", ["kip", *args]):
        return main()


DUAL_DATA = {
    "ipv4": {
        "version": 4,
        "public_ip": "203.0.113.42",
        "local_ip": "192.168.1.105",
    },
    "ipv6": {
        "version": 6,
        "public_ip": None,
        "local_ip": "2001:db8::42",
    },
}

INFO_DATA = {
    "ip": "8.8.8.8",
    "version": 4,
    "country": "United States",
    "country_code": "US",
    "region": "California",
    "city": "Mountain View",
    "isp": "Google LLC",
    "organization": "Google LLC",
    "asn": 15169,
    "timezone": "America/Los_Angeles",
}

CHECK_DATA = {
    "internet": True,
    "dns": True,
    "tcp": True,
    "https": True,
    "https_status_code": 200,
    "https_response_time_ms": 100.0,
    "ipv4": True,
    "ipv6": False,
    "public_ipv4": "203.0.113.42",
    "public_ipv6": None,
}


@pytest.mark.parametrize("flag", ["--dual", "-d"])
def test_dual_json(flag, capsys):
    with patch(
        "kaktekus_ip.cli.get_dual_stack",
        return_value=DUAL_DATA,
    ):
        assert run_cli(flag, "--json") == 0

    data = json.loads(capsys.readouterr().out)

    assert data == DUAL_DATA


def test_dual_text(capsys):
    with patch(
        "kaktekus_ip.cli.get_dual_stack",
        return_value=DUAL_DATA,
    ):
        assert run_cli("--dual", "--no-color") == 0

    output = capsys.readouterr().out

    assert "Dual Stack" in output
    assert "203.0.113.42" in output
    assert "Unavailable" in output


def test_dual_unavailable():
    data = {
        "ipv4": {
            "version": 4,
            "public_ip": None,
            "local_ip": None,
        },
        "ipv6": {
            "version": 6,
            "public_ip": None,
            "local_ip": None,
        },
    }

    with patch(
        "kaktekus_ip.cli.get_dual_stack",
        return_value=data,
    ):
        assert run_cli("--dual", "--json") == 1


@pytest.mark.parametrize("flag", ["--info", "-i"])
def test_info_json(flag, capsys):
    with (
        patch(
            "kaktekus_ip.cli.get_public_ip",
            return_value="8.8.8.8",
        ),
        patch(
            "kaktekus_ip.cli.get_ip_info",
            return_value=INFO_DATA,
        ),
    ):
        assert run_cli(flag, "--json") == 0

    data = json.loads(capsys.readouterr().out)

    assert data["version"] == 4
    assert data["public_ip"] == "8.8.8.8"
    assert data["info"] == INFO_DATA


def test_info_text(capsys):
    with (
        patch(
            "kaktekus_ip.cli.get_public_ip",
            return_value="8.8.8.8",
        ),
        patch(
            "kaktekus_ip.cli.get_ip_info",
            return_value=INFO_DATA,
        ),
    ):
        assert run_cli("--info", "--no-color") == 0

    output = capsys.readouterr().out

    assert "IP Information" in output
    assert "Google LLC" in output
    assert "AS15169" in output


def test_info_unavailable(capsys):
    with (
        patch(
            "kaktekus_ip.cli.get_public_ip",
            return_value="8.8.8.8",
        ),
        patch(
            "kaktekus_ip.cli.get_ip_info",
            return_value=None,
        ),
    ):
        assert run_cli("--info", "--json") == 1

    data = json.loads(capsys.readouterr().out)

    assert data["public_ip"] == "8.8.8.8"
    assert data["info"] is None


@pytest.mark.parametrize("flag", ["--check", "-c"])
def test_check_json(flag, capsys):
    with patch(
        "kaktekus_ip.cli.run_diagnostics",
        return_value=CHECK_DATA,
    ):
        assert run_cli(flag, "--json") == 0

    data = json.loads(capsys.readouterr().out)

    assert data == CHECK_DATA


def test_check_text(capsys):
    with patch(
        "kaktekus_ip.cli.run_diagnostics",
        return_value=CHECK_DATA,
    ):
        assert run_cli("--check", "--no-color") == 0

    output = capsys.readouterr().out

    assert "Network Check" in output
    assert "Connected" in output
    assert "100.00 ms" in output


def test_check_offline():
    data = {
        "internet": False,
        "dns": False,
        "tcp": False,
        "https": False,
        "https_status_code": None,
        "https_response_time_ms": None,
        "ipv4": False,
        "ipv6": False,
        "public_ipv4": None,
        "public_ipv6": None,
    }

    with patch(
        "kaktekus_ip.cli.run_diagnostics",
        return_value=data,
    ):
        assert run_cli("--check", "--json") == 1


def test_public_custom_timeout():
    with patch(
        "kaktekus_ip.cli.get_public_ip",
        return_value="8.8.8.8",
    ) as public_ip:
        assert run_cli("--public", "--timeout", "5") == 0

    public_ip.assert_called_once_with(4, 5.0)


def test_local_custom_timeout():
    with patch(
        "kaktekus_ip.cli.get_local_ip",
        return_value="192.168.1.105",
    ) as local_ip:
        assert run_cli("--local", "-t", "2.5") == 0

    local_ip.assert_called_once_with(4, 2.5)


def test_dual_custom_timeout():
    with patch(
        "kaktekus_ip.cli.get_dual_stack",
        return_value=DUAL_DATA,
    ) as dual:
        assert run_cli("--dual", "--timeout", "7") == 0

    dual.assert_called_once_with(7.0)


def test_check_custom_timeout():
    with patch(
        "kaktekus_ip.cli.run_diagnostics",
        return_value=CHECK_DATA,
    ) as diagnostics:
        assert run_cli("--check", "--timeout", "4") == 0

    diagnostics.assert_called_once_with(4.0)


@pytest.mark.parametrize(
    "value",
    ["0", "-1", "nan", "inf", "invalid"],
)
def test_invalid_timeout(value):
    with pytest.raises(SystemExit) as error:
        run_cli("--timeout", value)

    assert error.value.code == 2


@pytest.mark.parametrize(
    "args",
    [
        ("--dual", "--ipv4"),
        ("--dual", "--ipv6"),
        ("--check", "--ipv4"),
        ("--check", "--ipv6"),
        ("--info", "--check"),
        ("--public", "--dual"),
        ("--local", "--info"),
        ("--all", "--check"),
    ],
)
def test_conflicting_arguments(args):
    with pytest.raises(SystemExit) as error:
        run_cli(*args)

    assert error.value.code == 2
