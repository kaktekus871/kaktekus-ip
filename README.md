# 🌵 kaktekus-ip

![Version](https://img.shields.io/badge/version-0.5.0-green)
![Python](https://img.shields.io/badge/python-3.10%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)
![Platform](https://img.shields.io/badge/platform-macOS%20%7C%20Windows%20%7C%20Linux-lightgrey)

A lightweight, cross-platform command-line tool for displaying public and local IP addresses.

No need to open websites or search through system settings. Just run `kip` in your terminal.

## Features

- Public and local IP address detection.
- IPv4 and IPv6 support.
- Network interface listing.
- Automatic fallback IP services.
- Secure HTTPS requests with certificate verification.
- Colored terminal output.
- JSON output for scripts and automation.
- Network diagnostics.
- Designed for macOS, Windows, and Linux.

## Preview

```text
$ kip

🌵 kaktekus IP  v0.5.0

Public IPv4   203.0.113.42
Local IPv4    192.168.1.105
```

The IP addresses above are examples.

## Requirements

- Python 3.10 or newer.
- Internet connection for public IP detection.

## Installation

Download or clone the repository and open its directory in your terminal.

### macOS and Linux

```bash
python3 -m pip install .
```

### Windows

```powershell
py -m pip install .
```

All required dependencies are installed automatically.

Alternatively, if you have pipx installed:

```bash
pipx install .
```

## Usage

```bash
kip
```

### Available commands

| Command | Description |
|---|---|
| `kip` | Show public and local IPv4 |
| `kip -4` | Use IPv4 |
| `kip -6` | Use IPv6 |
| `kip -p` | Show public IP only |
| `kip -l` | Show local IP only |
| `kip -a` | Show network interfaces |
| `kip -a -4` | Show IPv4 interfaces |
| `kip -a -6` | Show IPv6 interfaces |
| `kip -j` | Output data as JSON |
| `kip --no-color` | Disable colors |
| `kip --debug` | Show diagnostic information |
| `kip -v` | Show application version |
| `kip -h` | Show help |

Options can be combined where applicable.

```bash
kip -p -6
kip -l -4
kip -a --json
kip -6 --debug
```

## JSON output

```bash
kip --json
```

Example:

```json
{
  "version": 4,
  "public_ip": "203.0.113.42",
  "local_ip": "192.168.1.105"
}
```

Unavailable IP addresses are represented as `null`.

Diagnostic messages are written to stderr and do not interfere with JSON output.

## VPN and IPv6

When using a VPN, the public IP address may belong to the VPN server.

The local IP address is determined by the operating system's selected network route and may belong to a virtual network interface.

Public IPv6 detection requires working IPv6 connectivity. An unavailable public IPv6 address does not necessarily indicate an application error.

## Privacy

Public IP detection uses external HTTPS services:

- ipify
- Amazon AWS Check IP
- icanhazip

These services receive network requests and can see the public IP address associated with the connection.

Local IP detection and network interface listing do not require requests to external IP services.

The application does not intentionally collect analytics, store IP address history, or transmit local network addresses to these services.

## Dependencies

- `certifi` — trusted SSL certificates.
- `psutil` — network interface information.
- `rich` — terminal formatting and colors.

## Development

Install the project with development dependencies:

```bash
python -m pip install -e ".[dev]"
```

Run tests:

```bash
python -m pytest
```

Check code quality:

```bash
python -m ruff check .
```

Format code:

```bash
python -m ruff format .
```

Check test coverage:

```bash
python -m pytest --cov=kaktekus_ip
```

Build the package:

```bash
python -m build
```

## Platform support

| Platform | Status |
|---|---|
| macOS | Tested |
| Windows | Tested via GitHub Actions |
| Linux | Tested via GitHub Actions |

## Roadmap

- [x] Public and local IPv4 detection
- [x] Command-line arguments
- [x] SSL certificate support
- [x] Fallback IP services
- [x] IPv6 support
- [x] Network interface listing
- [x] Colored terminal output
- [x] JSON output
- [x] Debug mode
- [ ] Complete automated testing
- [ ] Cross-platform verification
- [ ] PyPI publication
- [ ] Standalone executables
- [ ] Stable v1.0.0 release

## Contributing

Contributions, bug reports, and feature suggestions are welcome.

## Changelog

See [CHANGELOG.md](CHANGELOG.md) for the version history.

## License

This project is open-source software licensed under the [MIT License](LICENSE).

Copyright © 2026 kaktekus.

## Author

Developed by **kaktekus** 🌵

Simple tools for everyday tasks.
