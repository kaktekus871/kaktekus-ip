"""Command-line interface for kaktekus IP."""

import argparse
import json
import logging
import sys

from . import __version__
from .constants import DEFAULT_TIMEOUT
from .diagnostics import run_diagnostics
from .geo import get_ip_info
from .network import (
    get_dual_stack,
    get_interfaces,
    get_local_ip,
    get_public_ip,
    validate_timeout,
)
from .ui import (
    create_console,
    print_diagnostics,
    print_dual_stack,
    print_interfaces,
    print_ip_info,
    print_summary,
)


def print_json(data):
    """Print machine-readable JSON output."""
    print(json.dumps(data, indent=2, ensure_ascii=True))


def parse_timeout(value):
    """Parse and validate a CLI timeout."""
    try:
        timeout = float(value)
        validate_timeout(timeout)

        return timeout

    except ValueError as error:
        raise argparse.ArgumentTypeError(
            "Timeout must be a positive finite number."
        ) from error


def create_parser():
    """Create the command-line argument parser."""
    parser = argparse.ArgumentParser(
        prog="kip",
        description="Cross-platform IP address CLI tool",
        epilog="Simple tools for everyday tasks.",
    )

    modes = parser.add_mutually_exclusive_group()

    modes.add_argument(
        "-p",
        "--public",
        action="store_true",
        help="Show public IP address",
    )

    modes.add_argument(
        "-l",
        "--local",
        action="store_true",
        help="Show local IP address",
    )

    modes.add_argument(
        "-a",
        "--all",
        action="store_true",
        help="Show all network interfaces",
    )

    modes.add_argument(
        "-i",
        "--info",
        action="store_true",
        help="Show public IP geolocation information",
    )

    modes.add_argument(
        "-c",
        "--check",
        action="store_true",
        help="Run network connectivity diagnostics",
    )

    modes.add_argument(
        "-d",
        "--dual",
        action="store_true",
        help="Show both IPv4 and IPv6 addresses",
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
        "-t",
        "--timeout",
        type=parse_timeout,
        default=DEFAULT_TIMEOUT,
        metavar="SECONDS",
        help=(f"Network operation timeout in seconds (default: {DEFAULT_TIMEOUT:g})"),
    )

    parser.add_argument(
        "-j",
        "--json",
        action="store_true",
        help="Output results as JSON",
    )

    parser.add_argument(
        "--no-color",
        action="store_true",
        help="Disable colored output",
    )

    parser.add_argument(
        "--debug",
        action="store_true",
        help="Enable debug logging",
    )

    parser.add_argument(
        "-v",
        "--version",
        action="version",
        version=f"kaktekus-ip {__version__}",
    )

    return parser


def main():
    """Run the kaktekus IP command-line interface."""
    parser = create_parser()
    args = parser.parse_args()

    if args.ip_version is not None:
        if args.dual or args.check:
            parser.error("--ipv4 and --ipv6 cannot be combined with --dual or --check")

    if args.debug:
        logging.basicConfig(
            level=logging.DEBUG,
            format="%(levelname)s: %(message)s",
            stream=sys.stderr,
        )

    console = create_console(args.no_color)

    version = args.ip_version or 4
    timeout = args.timeout

    # Network interfaces
    if args.all:
        interfaces = get_interfaces(args.ip_version)

        if args.json:
            print_json({"interfaces": interfaces})
        else:
            print_interfaces(console, interfaces)

        return 0 if interfaces else 1

    # Dual-stack mode
    if args.dual:
        data = get_dual_stack(timeout)

        if args.json:
            print_json(data)
        else:
            print_dual_stack(console, data)

        available = any(
            result["public_ip"] or result["local_ip"] for result in data.values()
        )

        return 0 if available else 1

    # Network diagnostics
    if args.check:
        data = run_diagnostics(timeout)

        if args.json:
            print_json(data)
        else:
            print_diagnostics(console, data)

        return 0 if data["internet"] else 1

    # IP geolocation
    if args.info:
        public_ip = get_public_ip(version, timeout)
        info = get_ip_info(public_ip, timeout)

        if args.json:
            print_json(
                {
                    "version": version,
                    "public_ip": public_ip,
                    "info": info,
                }
            )
        else:
            print_ip_info(console, info)

        return 0 if info is not None else 1

    # Public IP only
    if args.public:
        public_ip = get_public_ip(version, timeout)

        if args.json:
            print_json(
                {
                    "version": version,
                    "public_ip": public_ip,
                }
            )
        else:
            print(public_ip or "Unavailable")

        return 0 if public_ip else 1

    # Local IP only
    if args.local:
        local_ip = get_local_ip(version, timeout)

        if args.json:
            print_json(
                {
                    "version": version,
                    "local_ip": local_ip,
                }
            )
        else:
            print(local_ip or "Unavailable")

        return 0 if local_ip else 1

    # Default mode
    public_ip = get_public_ip(version, timeout)
    local_ip = get_local_ip(version, timeout)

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
