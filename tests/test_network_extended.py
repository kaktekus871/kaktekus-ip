"""Tests for extended network functionality."""

from unittest.mock import MagicMock, patch

import pytest

from kaktekus_ip.network import (
    get_dual_stack,
    get_interfaces,
    get_ip_summary,
    get_local_ip,
    get_public_ip,
    get_ssl_context,
    validate_ip_version,
    validate_timeout,
)


@pytest.mark.parametrize("version", [4, 6])
def test_valid_ip_version(version):
    validate_ip_version(version)


@pytest.mark.parametrize(
    "version",
    [0, 1, 5, 7, None, "4", "6"],
)
def test_invalid_ip_version(version):
    with pytest.raises(ValueError):
        validate_ip_version(version)


@pytest.mark.parametrize(
    "timeout",
    [0.1, 1, 3.0, 5.5, 10],
)
def test_valid_timeout(timeout):
    validate_timeout(timeout)


@pytest.mark.parametrize(
    "timeout",
    [0, -1, -0.5, float("inf"), float("-inf"), float("nan")],
)
def test_invalid_timeout(timeout):
    with pytest.raises(ValueError):
        validate_timeout(timeout)


@pytest.mark.parametrize(
    "function",
    [
        get_public_ip,
        get_local_ip,
        get_ip_summary,
        get_interfaces,
    ],
)
def test_network_invalid_version(function):
    with pytest.raises(ValueError):
        function(5)


@pytest.mark.parametrize(
    "function",
    [
        get_public_ip,
        get_local_ip,
        get_ip_summary,
        get_dual_stack,
    ],
)
def test_network_invalid_timeout(function):
    with pytest.raises(ValueError):
        function(timeout=0)


def test_ssl_context_cache():
    get_ssl_context.cache_clear()

    try:
        with patch("kaktekus_ip.network.ssl.create_default_context") as create_context:
            first = get_ssl_context()
            second = get_ssl_context()

            assert first is second

            create_context.assert_called_once()

            first.load_verify_locations.assert_called_once()

    finally:
        get_ssl_context.cache_clear()


def test_public_ip_custom_timeout():
    response = MagicMock()

    response.__enter__.return_value.read.return_value = b"8.8.8.8"

    with patch(
        "kaktekus_ip.network.urllib.request.urlopen",
        return_value=response,
    ) as urlopen:
        assert get_public_ip(4, timeout=5) == "8.8.8.8"

    assert urlopen.call_args.kwargs["timeout"] == 5


def test_local_ip_custom_timeout():
    with patch("kaktekus_ip.network.socket.socket") as socket_factory:
        sock = socket_factory.return_value.__enter__.return_value

        sock.getsockname.return_value = (
            "192.168.1.105",
            12345,
        )

        assert get_local_ip(4, timeout=7) == "192.168.1.105"

        sock.settimeout.assert_called_once_with(7)


@pytest.mark.parametrize(
    ("version", "public_ip", "local_ip"),
    [
        (4, "8.8.8.8", "192.168.1.105"),
        (6, "2001:4860:4860::8888", "2001:db8::42"),
        (6, None, "2001:db8::42"),
        (4, None, None),
    ],
)
def test_get_ip_summary(version, public_ip, local_ip):
    with (
        patch(
            "kaktekus_ip.network.get_public_ip",
            return_value=public_ip,
        ) as public,
        patch(
            "kaktekus_ip.network.get_local_ip",
            return_value=local_ip,
        ) as local,
    ):
        result = get_ip_summary(version, timeout=5)

    assert result == {
        "version": version,
        "public_ip": public_ip,
        "local_ip": local_ip,
    }

    public.assert_called_once_with(version, 5)
    local.assert_called_once_with(version, 5)


@pytest.mark.parametrize(
    ("public_ipv4", "public_ipv6"),
    [
        ("8.8.8.8", "2001:4860:4860::8888"),
        ("8.8.8.8", None),
        (None, "2001:4860:4860::8888"),
        (None, None),
    ],
)
def test_get_dual_stack(public_ipv4, public_ipv6):
    expected = {
        "ipv4": {
            "version": 4,
            "public_ip": public_ipv4,
            "local_ip": "192.168.1.105",
        },
        "ipv6": {
            "version": 6,
            "public_ip": public_ipv6,
            "local_ip": "2001:db8::42",
        },
    }

    def mock_summary(version, timeout):
        assert timeout == 5

        return expected[f"ipv{version}"]

    with patch(
        "kaktekus_ip.network.get_ip_summary",
        side_effect=mock_summary,
    ) as summary:
        result = get_dual_stack(timeout=5)

    assert result == expected

    assert summary.call_count == 2

    assert {call.args for call in summary.call_args_list} == {
        (4, 5),
        (6, 5),
    }
