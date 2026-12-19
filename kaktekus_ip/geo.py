"""Public IP geolocation utilities."""

import ipaddress
import json
import logging
import urllib.request

from .constants import (
    DEFAULT_TIMEOUT,
    GEO_API_URL,
    GEO_MAX_RESPONSE_SIZE,
)
from .network import get_ssl_context, validate_timeout

logger = logging.getLogger(__name__)


def get_ip_info(ip, timeout=DEFAULT_TIMEOUT):
    """Return geolocation information for a public IP address."""
    validate_timeout(timeout)

    if not ip:
        return None

    try:
        address = ipaddress.ip_address(ip)
    except ValueError:
        logger.debug("Invalid IP address")
        return None

    if (
        not address.is_global
        or address.is_multicast
        or address.is_reserved
        or address.is_unspecified
    ):
        logger.debug("Geolocation requires a public unicast IP address")
        return None

    url = f"{GEO_API_URL}{address}"

    request = urllib.request.Request(
        url,
        headers={
            "Accept": "application/json",
            "User-Agent": "kaktekus-ip",
        },
    )

    logger.debug("Requesting IP geolocation")

    try:
        with urllib.request.urlopen(
            request,
            timeout=timeout,
            context=get_ssl_context(),
        ) as response:
            raw_data = response.read(GEO_MAX_RESPONSE_SIZE + 1)

        if len(raw_data) > GEO_MAX_RESPONSE_SIZE:
            logger.debug("Geolocation response is too large")
            return None

        data = json.loads(raw_data)

        if not isinstance(data, dict):
            return None

        if data.get("success") is not True:
            logger.debug("Geolocation service returned an error")
            return None

        if ipaddress.ip_address(data.get("ip", "")) != address:
            logger.debug("Geolocation IP address mismatch")
            return None

        connection = data.get("connection")
        timezone = data.get("timezone")

        if not isinstance(connection, dict):
            connection = {}

        if not isinstance(timezone, dict):
            timezone = {}

        return {
            "ip": str(address),
            "version": address.version,
            "country": data.get("country"),
            "country_code": data.get("country_code"),
            "region": data.get("region"),
            "city": data.get("city"),
            "isp": connection.get("isp"),
            "organization": connection.get("org"),
            "asn": connection.get("asn"),
            "timezone": timezone.get("id"),
        }

    except (OSError, ValueError) as error:
        logger.debug("Geolocation request failed: %s", error)
        return None
