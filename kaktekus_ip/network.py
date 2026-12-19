"""Network utilities for public and local IP address detection."""

import ipaddress
import logging
import math
import socket
import ssl
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from functools import lru_cache

import certifi
import psutil

from .constants import (
    DEFAULT_TIMEOUT,
    IP_SERVICES,
    LOCAL_IPV4_TARGET,
    LOCAL_IPV6_TARGET,
    MAX_RESPONSE_SIZE,
)

logger = logging.getLogger(__name__)


def validate_ip_version(version):
    """Validate the requested IP protocol version."""
    if version not in (4, 6):
        raise ValueError("IP version must be 4 or 6.")


def validate_timeout(timeout):
    """Validate the network timeout."""
    if not math.isfinite(timeout) or timeout <= 0:
        raise ValueError("Timeout must be a positive finite number.")


@lru_cache(maxsize=1)
def get_ssl_context():
    """Create and cache a secure SSL context."""
    context = ssl.create_default_context()
    context.load_verify_locations(cafile=certifi.where())
    return context


def get_public_ip(version=4, timeout=DEFAULT_TIMEOUT):
    """Return the public IP address or None if unavailable."""
    validate_ip_version(version)
    validate_timeout(timeout)

    context = get_ssl_context()

    for url in IP_SERVICES[version]:
        logger.debug("Requesting %s", url)

        try:
            with urllib.request.urlopen(
                url,
                timeout=timeout,
                context=context,
            ) as response:
                raw_ip = response.read(MAX_RESPONSE_SIZE).decode().strip()

                ip = ipaddress.ip_address(raw_ip)

                if ip.version == version:
                    logger.debug("Received IPv%s address", version)
                    return str(ip)

                logger.debug(
                    "Unexpected IP version: expected IPv%s, received IPv%s",
                    version,
                    ip.version,
                )

        except (OSError, ValueError) as error:
            logger.debug("%s: %s", url, error)

    logger.debug("All public IPv%s services failed", version)

    return None


def get_local_ip(version=4, timeout=DEFAULT_TIMEOUT):
    """Return the local IP selected by the operating system."""
    validate_ip_version(version)
    validate_timeout(timeout)

    if version == 6:
        family = socket.AF_INET6
        target = LOCAL_IPV6_TARGET
    else:
        family = socket.AF_INET
        target = LOCAL_IPV4_TARGET

    try:
        with socket.socket(family, socket.SOCK_DGRAM) as sock:
            sock.settimeout(timeout)
            sock.connect(target)

            return sock.getsockname()[0]

    except OSError as error:
        logger.debug("Local IPv%s: %s", version, error)

        return None


def get_ip_summary(version=4, timeout=DEFAULT_TIMEOUT):
    """Return public and local IP addresses for one protocol."""
    validate_ip_version(version)
    validate_timeout(timeout)

    return {
        "version": version,
        "public_ip": get_public_ip(version, timeout),
        "local_ip": get_local_ip(version, timeout),
    }


def get_dual_stack(timeout=DEFAULT_TIMEOUT):
    """Retrieve IPv4 and IPv6 information concurrently."""
    validate_timeout(timeout)

    with ThreadPoolExecutor(max_workers=2) as executor:
        ipv4_future = executor.submit(get_ip_summary, 4, timeout)
        ipv6_future = executor.submit(get_ip_summary, 6, timeout)

        return {
            "ipv4": ipv4_future.result(),
            "ipv6": ipv6_future.result(),
        }


def get_interfaces(version=None):
    """Return available network interfaces and IP addresses."""
    if version is not None:
        validate_ip_version(version)

    interfaces = {}
    stats = psutil.net_if_stats()

    for name, addresses in psutil.net_if_addrs().items():
        interface = {
            "up": stats[name].isup if name in stats else None,
            "ipv4": [],
            "ipv6": [],
        }

        for address in addresses:
            if address.family == socket.AF_INET:
                if version in (None, 4):
                    interface["ipv4"].append(address.address)

            elif address.family == socket.AF_INET6:
                if version in (None, 6):
                    interface["ipv6"].append(address.address)

        if interface["ipv4"] or interface["ipv6"]:
            interfaces[name] = interface

    return interfaces
