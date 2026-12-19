"""Tests for IP geolocation utilities."""

import json
from unittest.mock import MagicMock, patch

import pytest

from kaktekus_ip.geo import get_ip_info


def mock_response(data):
    response = MagicMock()
    response.__enter__.return_value.read.return_value = json.dumps(data).encode()
    return response


@pytest.mark.parametrize(
    ("ip", "version"),
    [
        ("8.8.8.8", 4),
        ("2001:4860:4860::8888", 6),
    ],
)
def test_get_ip_info_success(ip, version):
    data = {
        "success": True,
        "ip": ip,
        "country": "United States",
        "country_code": "US",
        "region": "California",
        "city": "Mountain View",
        "connection": {
            "isp": "Google LLC",
            "org": "Google LLC",
            "asn": 15169,
        },
        "timezone": {
            "id": "America/Los_Angeles",
        },
    }

    with patch(
        "kaktekus_ip.geo.urllib.request.urlopen",
        return_value=mock_response(data),
    ):
        result = get_ip_info(ip)

    assert result["ip"] == ip
    assert result["version"] == version
    assert result["country_code"] == "US"
    assert result["isp"] == "Google LLC"
    assert result["asn"] == 15169


@pytest.mark.parametrize(
    "ip",
    [
        None,
        "",
        "invalid",
        "127.0.0.1",
        "192.168.1.1",
        "10.0.0.1",
        "::1",
        "fe80::1",
        "0.0.0.0",
        "255.255.255.255",
        "224.0.0.1",
        "239.255.255.250",
        "ff02::1",
        "::",
    ],
)
def test_get_ip_info_invalid_or_private(ip):
    with patch("kaktekus_ip.geo.urllib.request.urlopen") as urlopen:
        assert get_ip_info(ip) is None
        urlopen.assert_not_called()


def test_get_ip_info_network_error():
    with patch(
        "kaktekus_ip.geo.urllib.request.urlopen",
        side_effect=OSError("Network unavailable"),
    ):
        assert get_ip_info("8.8.8.8") is None


def test_get_ip_info_api_error():
    data = {
        "success": False,
        "message": "Service unavailable",
    }

    with patch(
        "kaktekus_ip.geo.urllib.request.urlopen",
        return_value=mock_response(data),
    ):
        assert get_ip_info("8.8.8.8") is None


def test_get_ip_info_invalid_json():
    response = MagicMock()
    response.__enter__.return_value.read.return_value = b"invalid"

    with patch(
        "kaktekus_ip.geo.urllib.request.urlopen",
        return_value=response,
    ):
        assert get_ip_info("8.8.8.8") is None


def test_get_ip_info_missing_optional_fields():
    data = {
        "success": True,
        "ip": "8.8.8.8",
    }

    with patch(
        "kaktekus_ip.geo.urllib.request.urlopen",
        return_value=mock_response(data),
    ):
        result = get_ip_info("8.8.8.8")

    assert result["country"] is None
    assert result["isp"] is None
    assert result["asn"] is None
    assert result["timezone"] is None


def test_get_ip_info_mismatched_address():
    data = {
        "success": True,
        "ip": "1.1.1.1",
    }

    with patch(
        "kaktekus_ip.geo.urllib.request.urlopen",
        return_value=mock_response(data),
    ):
        assert get_ip_info("8.8.8.8") is None


@pytest.mark.parametrize(
    "timeout",
    [0, -1, float("inf"), float("nan")],
)
def test_get_ip_info_invalid_timeout(timeout):
    with pytest.raises(ValueError):
        get_ip_info("8.8.8.8", timeout=timeout)


@pytest.mark.parametrize(
    "data",
    [
        [],
        None,
        "invalid",
        123,
        {},
        {"success": True},
        {"success": True, "ip": None},
        {"success": True, "ip": "invalid"},
    ],
)
def test_get_ip_info_unexpected_response(data):
    with patch(
        "kaktekus_ip.geo.urllib.request.urlopen",
        return_value=mock_response(data),
    ):
        assert get_ip_info("8.8.8.8") is None


def test_get_ip_info_oversized_response():
    from kaktekus_ip.constants import GEO_MAX_RESPONSE_SIZE

    response = MagicMock()

    response.__enter__.return_value.read.return_value = b"x" * (
        GEO_MAX_RESPONSE_SIZE + 1
    )

    with patch(
        "kaktekus_ip.geo.urllib.request.urlopen",
        return_value=response,
    ):
        assert get_ip_info("8.8.8.8") is None


def test_get_ip_info_invalid_nested_fields():
    data = {
        "success": True,
        "ip": "8.8.8.8",
        "connection": [],
        "timezone": "invalid",
    }

    with patch(
        "kaktekus_ip.geo.urllib.request.urlopen",
        return_value=mock_response(data),
    ):
        result = get_ip_info("8.8.8.8")

    assert result is not None
    assert result["isp"] is None
    assert result["asn"] is None
    assert result["timezone"] is None
