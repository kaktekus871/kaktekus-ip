from rich.console import Console
from rich.table import Table
from rich.text import Text

from . import __version__


def create_console(no_color=False):
    return Console(
        no_color=no_color,
        color_system=None if no_color else "auto",
    )


def print_header(console, title="kaktekus IP"):
    header = Text()

    header.append(
        f"🌵 {title}",
        style="bold green",
    )

    header.append(
        f"  v{__version__}",
        style="dim",
    )

    console.print(header)
    console.print()


def format_ip(ip, color):
    if ip:
        return Text(ip, style=color)

    return Text("Unavailable", style="yellow")


def print_summary(console, public_ip, local_ip, version):
    print_header(console)

    table = Table.grid(padding=(0, 3))
    table.add_column(style="dim")
    table.add_column()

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
    print_header(console, "Network interfaces")

    if not interfaces:
        console.print(
            "No interfaces found",
            style="yellow",
        )
        return

    for name, info in interfaces.items():
        status, color = {
            True: ("UP", "green"),
            False: ("DOWN", "red"),
            None: ("UNKNOWN", "yellow"),
        }[info["up"]]

        header = Text(name, style="bold")
        header.append(f"  {status}", style=color)

        console.print(header)

        for ip in info["ipv4"]:
            console.print(Text(f"  IPv4: {ip}", style="cyan"))

        for ip in info["ipv6"]:
            console.print(Text(f"  IPv6: {ip}", style="blue"))

        console.print()
