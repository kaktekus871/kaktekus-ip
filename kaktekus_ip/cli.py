import argparse
import json
import logging
import sys

from . import __version__
from .network import (
    get_interfaces,
    get_local_ip,
    get_public_ip,
)
from .ui import (
    create_console,
    print_interfaces,
    print_summary,
)


def print_json(data):
    print(json.dumps(data, indent=2, ensure_ascii=True))


def main():
    parser = argparse.ArgumentParser(
        prog="kip",
        description="Cross-platform IP address CLI tool",
    )

    mode = parser.add_mutually_exclusive_group()

    mode.add_argument(
        "-p",
        "--public",
        action="store_true",
        help="Show public IP address",
    )

    mode.add_argument(
        "-l",
        "--local",
        action="store_true",
        help="Show local IP address",
    )

    mode.add_argument(
        "-a",
        "--all",
        action="store_true",
        help="Show all interfaces with IP addresses",
    )

    family = parser.add_mutually_exclusive_group()

    family.add_argument(
        "-4",
        "--ipv4",
        dest="ip_version",
        action="store_const",
        const=4,
        help="Use IPv4",
    )

    family.add_argument(
        "-6",
        "--ipv6",
        dest="ip_version",
        action="store_const",
        const=6,
        help="Use IPv6",
    )

    parser.add_argument(
        "-j",
        "--json",
        action="store_true",
        help="Output data as JSON",
    )

    parser.add_argument(
        "--no-color",
        action="store_true",
        help="Disable colored output",
    )

    parser.add_argument(
        "--debug",
        action="store_true",
        help="Show network diagnostic information",
    )

    parser.add_argument(
        "-v",
        "--version",
        action="version",
        version=f"kaktekus-ip {__version__}",
    )

    args = parser.parse_args()

    if args.debug:
        logging.basicConfig(
            level=logging.DEBUG,
            format="%(levelname)s: %(message)s",
            stream=sys.stderr,
        )

    console = create_console(args.no_color)

    if args.all:
        interfaces = get_interfaces(args.ip_version)

        if args.json:
            print_json({"interfaces": interfaces})
        else:
            print_interfaces(console, interfaces)

        return 0 if interfaces else 1

    version = args.ip_version or 4

    if args.public:
        ip = get_public_ip(version)

        if args.json:
            print_json(
                {
                    "version": version,
                    "public_ip": ip,
                }
            )
        else:
            print(ip or "Unavailable")

        return 0 if ip else 1

    if args.local:
        ip = get_local_ip(version)

        if args.json:
            print_json(
                {
                    "version": version,
                    "local_ip": ip,
                }
            )
        else:
            print(ip or "Unavailable")

        return 0 if ip else 1

    public_ip = get_public_ip(version)
    local_ip = get_local_ip(version)

    if args.json:
        print_json(
            {
                "version": version,
                "public_ip": public_ip,
                "local_ip": local_ip,
            }
        )
    else:
        print_summary(
            console,
            public_ip,
            local_ip,
            version,
        )

    return 0 if public_ip and local_ip else 1
