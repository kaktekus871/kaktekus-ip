import ipaddress
import logging
import socket
import ssl
import urllib.request

import certifi
import psutil

logger = logging.getLogger(__name__)


IP_SERVICES = {
    4: (
        "https://api.ipify.org",
        "https://checkip.amazonaws.com",
        "https://ipv4.icanhazip.com",
    ),
    6: (
        "https://api6.ipify.org",
        "https://ipv6.icanhazip.com",
    ),
}


def get_public_ip(version=4):
    context = ssl.create_default_context()
    context.load_verify_locations(cafile=certifi.where())

    for url in IP_SERVICES[version]:
        logger.debug("Requesting %s", url)

        try:
            with urllib.request.urlopen(
                url,
                timeout=3,
                context=context,
            ) as response:
                raw_ip = response.read(128).decode().strip()
                ip = ipaddress.ip_address(raw_ip)

                if ip.version == version:
                    logger.debug("Received IPv%s address", version)
                    return str(ip)

                logger.debug("Unexpected IP version")

        except (OSError, ValueError) as error:
            logger.debug("%s: %s", url, error)

    logger.debug("All public IP services failed")
    return None


def get_local_ip(version=4):
    if version == 6:
        family = socket.AF_INET6
        target = ("2001:4860:4860::8888", 80, 0, 0)
    else:
        family = socket.AF_INET
        target = ("8.8.8.8", 80)

    try:
        with socket.socket(
            family,
            socket.SOCK_DGRAM,
        ) as sock:
            sock.connect(target)
            return sock.getsockname()[0]

    except OSError as error:
        logger.debug("Local IPv%s: %s", version, error)
        return None


def get_interfaces(version=None):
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
