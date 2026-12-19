"""Cross-platform network diagnostics."""

import logging
import socket
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor

from .constants import (
    DEFAULT_TIMEOUT,
    DNS_CHECK_HOST,
    HTTPS_CHECK_HOST,
    HTTPS_CHECK_PORT,
    HTTPS_CHECK_URL,
)
from .network import (
    get_public_ip,
    get_ssl_context,
    validate_timeout,
)

logger = logging.getLogger(__name__)


def check_dns():
    """Check whether the system can resolve a hostname."""
    try:
        addresses = socket.getaddrinfo(
            DNS_CHECK_HOST,
            HTTPS_CHECK_PORT,
            type=socket.SOCK_STREAM,
        )

        return bool(addresses)

    except OSError as error:
        logger.debug("DNS check failed: %s", error)
        return False


def check_tcp(timeout=DEFAULT_TIMEOUT):
    """Check TCP connectivity to an external HTTPS endpoint."""
    validate_timeout(timeout)

    try:
        with socket.create_connection(
            (HTTPS_CHECK_HOST, HTTPS_CHECK_PORT),
            timeout=timeout,
        ):
            return True

    except OSError as error:
        logger.debug("TCP check failed: %s", error)
        return False


def check_https(timeout=DEFAULT_TIMEOUT):
    """Check HTTPS connectivity and measure response time."""
    validate_timeout(timeout)

    started = time.perf_counter()

    request = urllib.request.Request(
        HTTPS_CHECK_URL,
        headers={
            "User-Agent": "kaktekus-ip",
        },
    )

    try:
        with urllib.request.urlopen(
            request,
            timeout=timeout,
            context=get_ssl_context(),
        ) as response:
            status = response.status

        elapsed = (time.perf_counter() - started) * 1000

        available = 200 <= status < 400

        return {
            "available": available,
            "status_code": status,
            "response_time_ms": (round(elapsed, 2) if available else None),
        }

    except urllib.error.HTTPError as error:
        logger.debug("HTTPS returned status %s", error.code)

        return {
            "available": False,
            "status_code": error.code,
            "response_time_ms": None,
        }

    except (OSError, ValueError) as error:
        logger.debug("HTTPS check failed: %s", error)

        return {
            "available": False,
            "status_code": None,
            "response_time_ms": None,
        }


def run_diagnostics(timeout=DEFAULT_TIMEOUT):
    """Run network connectivity checks concurrently."""
    validate_timeout(timeout)

    with ThreadPoolExecutor(max_workers=5) as executor:
        dns_future = executor.submit(check_dns)

        tcp_future = executor.submit(
            check_tcp,
            timeout,
        )

        https_future = executor.submit(
            check_https,
            timeout,
        )

        ipv4_future = executor.submit(
            get_public_ip,
            4,
            timeout,
        )

        ipv6_future = executor.submit(
            get_public_ip,
            6,
            timeout,
        )

        dns = dns_future.result()
        tcp = tcp_future.result()
        https = https_future.result()
        ipv4 = ipv4_future.result()
        ipv6 = ipv6_future.result()

    internet = tcp or https["available"] or ipv4 is not None or ipv6 is not None

    return {
        "internet": internet,
        "dns": dns,
        "tcp": tcp,
        "https": https["available"],
        "https_status_code": https["status_code"],
        "https_response_time_ms": https["response_time_ms"],
        "ipv4": ipv4 is not None,
        "ipv6": ipv6 is not None,
        "public_ipv4": ipv4,
        "public_ipv6": ipv6,
    }
