"""Tests for network diagnostics."""

import socket
import urllib.error
from unittest.mock import MagicMock, patch

import pytest

from kaktekus_ip.diagnostics import (
    check_dns,
    check_https,
    check_tcp,
    run_diagnostics,
)


def test_check_dns_success():
    with patch(
        "kaktekus_ip.diagnostics.socket.getaddrinfo",
        return_value=[
            (
                socket.AF_INET,
                socket.SOCK_STREAM,
                6,
                "",
                ("93.184.216.34", 443),
            )
        ],
    ):
        assert check_dns() is True


def test_check_dns_failure():
    with patch(
        "kaktekus_ip.diagnostics.socket.getaddrinfo",
        side_effect=socket.gaierror("DNS unavailable"),
    ):
        assert check_dns() is False


def test_check_dns_empty():
    with patch(
        "kaktekus_ip.diagnostics.socket.getaddrinfo",
        return_value=[],
    ):
        assert check_dns() is False


def test_check_tcp_success():
    with patch("kaktekus_ip.diagnostics.socket.create_connection") as connection:
        assert check_tcp() is True
        connection.assert_called_once()


def test_check_tcp_failure():
    with patch(
        "kaktekus_ip.diagnostics.socket.create_connection",
        side_effect=OSError("Connection failed"),
    ):
        assert check_tcp() is False


def test_check_tcp_custom_timeout():
    with patch("kaktekus_ip.diagnostics.socket.create_connection") as connection:
        assert check_tcp(timeout=5) is True

    assert connection.call_args.kwargs["timeout"] == 5


def test_check_https_success():
    response = MagicMock()
    response.__enter__.return_value.status = 200

    with patch(
        "kaktekus_ip.diagnostics.urllib.request.urlopen",
        return_value=response,
    ):
        result = check_https()

    assert result["available"] is True
    assert result["status_code"] == 200
    assert result["response_time_ms"] >= 0


def test_check_https_failure():
    with patch(
        "kaktekus_ip.diagnostics.urllib.request.urlopen",
        side_effect=OSError("HTTPS unavailable"),
    ):
        result = check_https()

    assert result == {
        "available": False,
        "status_code": None,
        "response_time_ms": None,
    }


def test_check_https_http_error():
    error = urllib.error.HTTPError(
        url="https://example.com/",
        code=503,
        msg="Service unavailable",
        hdrs=None,
        fp=None,
    )

    with patch(
        "kaktekus_ip.diagnostics.urllib.request.urlopen",
        side_effect=error,
    ):
        result = check_https()

    assert result["available"] is False
    assert result["status_code"] == 503
    assert result["response_time_ms"] is None


def test_run_diagnostics_connected():
    https_result = {
        "available": True,
        "status_code": 200,
        "response_time_ms": 100.0,
    }

    def mock_public_ip(version, timeout):
        return {
            4: "203.0.113.42",
            6: "2001:db8::42",
        }[version]

    with (
        patch(
            "kaktekus_ip.diagnostics.check_dns",
            return_value=True,
        ),
        patch(
            "kaktekus_ip.diagnostics.check_tcp",
            return_value=True,
        ),
        patch(
            "kaktekus_ip.diagnostics.check_https",
            return_value=https_result,
        ),
        patch(
            "kaktekus_ip.diagnostics.get_public_ip",
            side_effect=mock_public_ip,
        ),
    ):
        result = run_diagnostics()

    assert result["internet"] is True
    assert result["dns"] is True
    assert result["tcp"] is True
    assert result["https"] is True
    assert result["ipv4"] is True
    assert result["ipv6"] is True


def test_run_diagnostics_ipv6_unavailable():
    https_result = {
        "available": True,
        "status_code": 200,
        "response_time_ms": 100.0,
    }

    def mock_public_ip(version, timeout):
        return "203.0.113.42" if version == 4 else None

    with (
        patch(
            "kaktekus_ip.diagnostics.check_dns",
            return_value=True,
        ),
        patch(
            "kaktekus_ip.diagnostics.check_tcp",
            return_value=True,
        ),
        patch(
            "kaktekus_ip.diagnostics.check_https",
            return_value=https_result,
        ),
        patch(
            "kaktekus_ip.diagnostics.get_public_ip",
            side_effect=mock_public_ip,
        ),
    ):
        result = run_diagnostics()

    assert result["internet"] is True
    assert result["ipv4"] is True
    assert result["ipv6"] is False
    assert result["public_ipv6"] is None


def test_run_diagnostics_offline():
    https_result = {
        "available": False,
        "status_code": None,
        "response_time_ms": None,
    }

    with (
        patch(
            "kaktekus_ip.diagnostics.check_dns",
            return_value=False,
        ),
        patch(
            "kaktekus_ip.diagnostics.check_tcp",
            return_value=False,
        ),
        patch(
            "kaktekus_ip.diagnostics.check_https",
            return_value=https_result,
        ),
        patch(
            "kaktekus_ip.diagnostics.get_public_ip",
            return_value=None,
        ),
    ):
        result = run_diagnostics()

    assert result["internet"] is False
    assert result["dns"] is False
    assert result["tcp"] is False
    assert result["https"] is False
    assert result["ipv4"] is False
    assert result["ipv6"] is False


@pytest.mark.parametrize(
    "function",
    [
        check_tcp,
        check_https,
        run_diagnostics,
    ],
)
@pytest.mark.parametrize(
    "timeout",
    [
        0,
        -1,
        float("inf"),
        float("nan"),
    ],
)
def test_invalid_timeout(function, timeout):
    with pytest.raises(ValueError):
        function(timeout=timeout)
