import socket
from unittest.mock import MagicMock, patch

import pytest

from kaktekus_ip.network import (
    get_interfaces,
    get_local_ip,
    get_public_ip,
)


@pytest.mark.parametrize(
    "version, address",
    [
        (4, "203.0.113.42"),
        (6, "2001:db8::42"),
    ],
)
def test_public_ip(version, address):
    with patch("kaktekus_ip.network.urllib.request.urlopen") as mock:
        response = mock.return_value.__enter__.return_value
        response.read.return_value = address.encode()

        assert get_public_ip(version) == address


def test_public_ip_unavailable():
    with patch(
        "kaktekus_ip.network.urllib.request.urlopen",
        side_effect=OSError("Network unavailable"),
    ):
        assert get_public_ip() is None


def test_public_ip_invalid():
    with patch("kaktekus_ip.network.urllib.request.urlopen") as mock:
        response = mock.return_value.__enter__.return_value
        response.read.return_value = b"Invalid IP"

        assert get_public_ip() is None


def test_public_ip_wrong_version():
    with patch("kaktekus_ip.network.urllib.request.urlopen") as mock:
        response = mock.return_value.__enter__.return_value
        response.read.return_value = b"2001:db8::42"

        assert get_public_ip(4) is None


def test_public_ip_fallback():
    response = MagicMock()

    response.__enter__.return_value.read.return_value = b"203.0.113.42"

    with patch(
        "kaktekus_ip.network.urllib.request.urlopen",
        side_effect=[
            OSError("First service unavailable"),
            response,
        ],
    ) as mock:
        assert get_public_ip() == "203.0.113.42"
        assert mock.call_count == 2


@pytest.mark.parametrize(
    "version, address",
    [
        (4, ("192.168.1.105", 12345)),
        (6, ("2001:db8::105", 12345, 0, 0)),
    ],
)
def test_local_ip(version, address):
    with patch("kaktekus_ip.network.socket.socket") as mock:
        sock = mock.return_value.__enter__.return_value
        sock.getsockname.return_value = address

        assert get_local_ip(version) == address[0]


def test_local_ip_unavailable():
    with patch(
        "kaktekus_ip.network.socket.socket",
        side_effect=OSError("No route"),
    ):
        assert get_local_ip() is None


@pytest.mark.parametrize("version", [None, 4, 6])
def test_interfaces(version):
    ipv4 = MagicMock(
        family=socket.AF_INET,
        address="192.168.1.105",
    )

    ipv6 = MagicMock(
        family=socket.AF_INET6,
        address="fe80::1234",
    )

    with (
        patch(
            "kaktekus_ip.network.psutil.net_if_addrs",
            return_value={"test0": [ipv4, ipv6]},
        ),
        patch(
            "kaktekus_ip.network.psutil.net_if_stats",
            return_value={"test0": MagicMock(isup=True)},
        ),
    ):
        result = get_interfaces(version)

        assert result["test0"]["up"] is True

        assert result["test0"]["ipv4"] == (
            ["192.168.1.105"] if version in (None, 4) else []
        )

        assert result["test0"]["ipv6"] == (
            ["fe80::1234"] if version in (None, 6) else []
        )
