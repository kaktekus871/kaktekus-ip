"""Rich terminal interface for kaktekus IP."""

from rich.console import Console
from rich.table import Table
from rich.text import Text

from . import __version__


def create_console(no_color=False):
    """Create the application console."""
    return Console(
        no_color=no_color,
        color_system=None if no_color else "auto",
    )


def print_header(console, title="kaktekus IP"):
    """Print the application header."""
    header = Text()

    header.append(f"🌵 {title}", style="bold green")
    header.append(f"  v{__version__}", style="dim")

    console.print(header)
    console.print()


def format_ip(ip, color):
    """Format an IP address for terminal output."""
    if ip:
        return Text(str(ip), style=color)

    return Text("Unavailable", style="yellow")


def format_value(value, color="cyan"):
    """Format an optional value."""
    if value is None or value == "":
        return Text("Unavailable", style="yellow")

    return Text(str(value), style=color)


def format_status(
    available,
    success="Available",
    failure="Unavailable",
):
    """Format a network status."""
    if available:
        return Text(success, style="green")

    return Text(failure, style="yellow")


def create_table():
    """Create a standard information table."""
    table = Table.grid(padding=(0, 3))

    table.add_column(style="dim")
    table.add_column()

    return table


def print_summary(console, public_ip, local_ip, version):
    """Print public and local IP addresses."""
    print_header(console)

    table = create_table()

    table.add_row(
        f"Public IPv{version}",
        format_ip(public_ip, "green"),
    )

    table.add_row(
        f"Local IPv{version}",
        format_ip(local_ip, "cyan"),
    )

    console.print(table)


def print_interfaces(console, interfaces):
    """Print available network interfaces."""
    print_header(console, "Network interfaces")

    if not interfaces:
        console.print(
            "No network interfaces found.",
            style="yellow",
        )
        return

    for name, interface in interfaces.items():
        heading = Text(name, style="bold")

        if interface["up"] is True:
            heading.append("  UP", style="green")

        elif interface["up"] is False:
            heading.append("  DOWN", style="red")

        else:
            heading.append("  UNKNOWN", style="yellow")

        console.print(heading)

        for ip in interface["ipv4"]:
            console.print(Text(f"  IPv4: {ip}", style="cyan"))

        for ip in interface["ipv6"]:
            console.print(Text(f"  IPv6: {ip}", style="blue"))

        console.print()


def print_dual_stack(console, data):
    """Print IPv4 and IPv6 information."""
    print_header(console, "Dual Stack")

    for key, color in (
        ("ipv4", "green"),
        ("ipv6", "blue"),
    ):
        result = data[key]
        version = result["version"]

        console.print(
            f"IPv{version}",
            style=f"bold {color}",
        )

        table = create_table()

        table.add_row(
            f"Public IPv{version}",
            format_ip(result["public_ip"], "green"),
        )

        table.add_row(
            f"Local IPv{version}",
            format_ip(result["local_ip"], "cyan"),
        )

        console.print(table)
        console.print()


def print_ip_info(console, info):
    """Print public IP geolocation information."""
    print_header(console, "IP Information")

    if info is None:
        console.print(
            "IP information unavailable.",
            style="yellow",
        )
        return

    table = create_table()

    country = info.get("country")
    country_code = info.get("country_code")
    asn = info.get("asn")

    if country and country_code:
        country = f"{country} ({country_code})"

    elif country_code:
        country = country_code

    if asn is not None:
        asn = str(asn)

        if not asn.upper().startswith("AS"):
            asn = f"AS{asn}"

    table.add_row(
        f"Public IPv{info['version']}",
        format_ip(info["ip"], "green"),
    )

    fields = (
        ("Country", country),
        ("Region", info.get("region")),
        ("City", info.get("city")),
        ("ISP", info.get("isp")),
        ("Organization", info.get("organization")),
        ("ASN", asn),
        ("Timezone", info.get("timezone")),
    )

    for label, value in fields:
        table.add_row(label, format_value(value))

    console.print(table)


def print_diagnostics(console, data):
    """Print network diagnostic results."""
    print_header(console, "Network Check")

    table = create_table()

    table.add_row(
        "Internet",
        format_status(
            data["internet"],
            success="Connected",
            failure="Not detected",
        ),
    )

    checks = (
        ("DNS resolution", "dns"),
        ("TCP connection", "tcp"),
        ("HTTPS", "https"),
        ("Public IPv4", "ipv4"),
        ("Public IPv6", "ipv6"),
    )

    for label, key in checks:
        table.add_row(
            label,
            format_status(data[key]),
        )

    console.print(table)
    console.print()

    details = create_table()

    details.add_row(
        "HTTPS status",
        format_value(data["https_status_code"]),
    )

    response_time = data["https_response_time_ms"]

    if response_time is not None:
        response_time = f"{response_time:.2f} ms"

    details.add_row(
        "Response time",
        format_value(response_time),
    )

    console.print(details)
