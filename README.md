# 🌵 kaktekus IP

[![PyPI](https://img.shields.io/pypi/v/kaktekus-ip)](https://pypi.org/project/kaktekus-ip/)
[![Python](https://img.shields.io/pypi/pyversions/kaktekus-ip)](https://pypi.org/project/kaktekus-ip/)
[![Tests](https://github.com/kaktekus871/kaktekus-ip/actions/workflows/tests.yml/badge.svg)](https://github.com/kaktekus871/kaktekus-ip/actions/workflows/tests.yml)
[![GitHub Release](https://img.shields.io/github/v/release/kaktekus871/kaktekus-ip?include_prereleases)](https://github.com/kaktekus871/kaktekus-ip/releases)
[![License](https://img.shields.io/github/license/kaktekus871/kaktekus-ip)](LICENSE)
[![Platform](https://img.shields.io/badge/platform-macOS%20%7C%20Windows%20%7C%20Linux-blue)](https://github.com/kaktekus871/kaktekus-ip)
[![Downloads](https://img.shields.io/pypi/dm/kaktekus-ip)](https://pypi.org/project/kaktekus-ip/)

A lightweight, cross-platform command-line utility for IP address discovery, IP geolocation, network interface inspection, and network connectivity diagnostics.

**Simple tools for everyday tasks.**

## Features

- Public and local IPv4 detection
- Public and local IPv6 detection
- Concurrent dual-stack IP discovery
- Network interface inspection
- Public IP geolocation
- Country, region, city, ISP, organization, ASN, and timezone information
- DNS, TCP, HTTPS, IPv4, and IPv6 diagnostics
- HTTPS response time measurement
- Configurable network operation timeout
- Automatic fallback between public IP services
- Secure HTTPS connections
- Cached SSL context
- Rich terminal interface
- Machine-readable JSON output
- Optional colorless output
- Debug logging
- Cross-platform compatibility
- Standalone executable builds
- Automated testing and release workflows

## Requirements

- Python 3.10 or newer when installing the Python package
- Internet connectivity for public IP discovery, geolocation, and external connectivity checks

Standalone executables do not require a separate Python installation.

## Installation

### PyPI

```bash
python -m pip install kaktekus-ip
```

### pipx (recommended)

```bash
pipx install kaktekus-ip
```

### Standalone executables

Download an archive for your operating system from [GitHub Releases](https://github.com/kaktekus871/kaktekus-ip/releases).

Available build targets:

| Platform | Architecture |
|---|---|
| macOS | Apple Silicon (ARM64) |
| macOS | Intel (x64) |
| Windows | x64 |
| Linux | x64 |

Extract the archive and run the included `kip` or `kip.exe` executable.

Standalone builds may be subject to operating system security restrictions. Linux compatibility depends on the distribution and system libraries.

### Install from source

```bash
git clone https://github.com/kaktekus871/kaktekus-ip.git
cd kaktekus-ip
python -m pip install .
```

## Quick Start

```bash
kip
```

Example output:

```text
🌵 kaktekus IP  v0.6.0

Public IPv4   203.0.113.42
Local IPv4    192.168.1.105
```

## Usage

| Command | Description |
|---|---|
| `kip` | Show public and local IPv4 |
| `kip -p`, `kip --public` | Show public IP only |
| `kip -l`, `kip --local` | Show local IP only |
| `kip -a`, `kip --all` | Show network interfaces |
| `kip -4`, `kip --ipv4` | Select IPv4 |
| `kip -6`, `kip --ipv6` | Select IPv6 |
| `kip -d`, `kip --dual` | Show IPv4 and IPv6 |
| `kip -i`, `kip --info` | Show public IP geolocation |
| `kip -c`, `kip --check` | Run network diagnostics |
| `kip -t 5`, `kip --timeout 5` | Set network operation timeout |
| `kip -j`, `kip --json` | Enable JSON output |
| `kip --no-color` | Disable colored output |
| `kip --debug` | Enable debug logging |
| `kip -v`, `kip --version` | Show application version |
| `kip -h`, `kip --help` | Show command-line help |

The public, local, interfaces, information, diagnostics, and dual-stack modes are mutually exclusive.

IPv4 and IPv6 selectors cannot be combined with dual-stack or diagnostics mode.

The application can also be executed as a Python module:

```bash
python -m kaktekus_ip
```

## Dual Stack

```bash
kip --dual
```

```text
🌵 Dual Stack  v0.6.0

IPv4
Public IPv4   203.0.113.42
Local IPv4    192.168.1.105

IPv6
Public IPv6   Unavailable
Local IPv6    2001:db8::42
```

IPv4 and IPv6 discovery run concurrently.

Unavailable IPv6 connectivity does not necessarily indicate a problem with the application or the network.

## IP Geolocation

```bash
kip --info
```

```text
🌵 IP Information  v0.6.0

Public IPv4    203.0.113.42
Country        Netherlands (NL)
Region         North Holland
City           Amsterdam
ISP            Example Networks
Organization   Example Networks
ASN            AS64496
Timezone       Europe/Amsterdam
```

To request IPv6 information:

```bash
kip --info -6
```

Geolocation data is provided by IPWhois through its external API and is subject to the provider's terms and availability.

IP geolocation is approximate and may describe a VPN, proxy, hosting provider, or network gateway rather than the physical location of a device.

## Network Diagnostics

```bash
kip --check
```

```text
🌵 Network Check  v0.6.0

Internet         Connected
DNS resolution   Available
TCP connection   Available
HTTPS            Available
Public IPv4      Available
Public IPv6      Unavailable

HTTPS status     200
Response time    124.80 ms
```

Diagnostics include:

- System hostname resolution
- External TCP connectivity
- HTTPS connectivity
- HTTPS response status
- HTTPS response time
- Public IPv4 availability
- Public IPv6 availability

Checks run concurrently.

The diagnostics test selected external endpoints. They do not guarantee connectivity to every internet service.

HTTPS response time is not equivalent to ICMP ping latency.

## Network Timeout

```bash
kip --timeout 5
kip --dual --timeout 2.5
kip --check --timeout 10
```

The default network operation timeout is 3 seconds.

The timeout must be a positive, finite number.

It applies to individual network operations rather than the entire application runtime. DNS resolution and fallback requests may increase the total execution time.

## JSON Output

JSON output is suitable for scripts and automation.

```bash
kip --json
```

```json
{
  "version": 4,
  "public_ip": "203.0.113.42",
  "local_ip": "192.168.1.105"
}
```

Extended JSON modes:

```bash
kip --dual --json
kip --info --json
kip --check --json
kip --all --json
```

Unavailable IP addresses and optional information are represented by `null`.

Debug logging is written to standard error rather than standard output.

All IP addresses, locations, and timings shown in the examples are illustrative.

## Exit Codes

| Code | Description |
|---|---|
| 0 | Requested operation succeeded |
| 1 | Requested information or connectivity was unavailable |
| 2 | Invalid command-line arguments |

In dual-stack mode, at least one available IP address is sufficient for success.

In diagnostics mode, at least one successful external connectivity check is sufficient for success.

## Updating

Using pip:

```bash
python -m pip install --upgrade kaktekus-ip
```

Using pipx:

```bash
pipx upgrade kaktekus-ip
```

## Uninstalling

Using pip:

```bash
python -m pip uninstall kaktekus-ip
```

Using pipx:

```bash
pipx uninstall kaktekus-ip
```

## Privacy and External Services

kaktekus IP does not intentionally collect analytics or transmit telemetry to the project author.

Public IP discovery uses external HTTPS services:

- api.ipify.org
- api6.ipify.org
- checkip.amazonaws.com
- ipv4.icanhazip.com
- ipv6.icanhazip.com

The optional geolocation mode uses:

- ipwho.is

Network diagnostics additionally use:

- example.com

External services can observe the source IP address of incoming connections. Geolocation requests also contain the public IP address being queried.

Geolocation is requested only when the information mode is explicitly selected.

Local IP discovery uses operating system routing information. Network interface inspection uses local system information.

Third-party services are governed by their respective privacy policies and terms of service.

IPWhois resources:

- [API documentation](https://ipwhois.io/documentation)
- [Terms of service](https://ipwhois.io/terms)

## Security

- HTTPS certificate verification is enabled.
- System certificate authorities and the certifi CA bundle are used.
- Public IP responses are validated.
- Geolocation requests exclude private and selected special-purpose IP addresses.
- Geolocation response sizes are limited.
- Network failures are handled without intentionally disabling certificate verification.
- No API credentials are embedded in the application.

## Dependencies

| Dependency | Purpose |
|---|---|
| certifi | Trusted CA certificate bundle |
| psutil | Network interface information |
| rich | Terminal output |

The application also uses Python standard library modules for networking, concurrency, JSON processing, and command-line argument parsing.

## Platform Support

- macOS
- Windows
- Linux

Automated tests are configured for Python 3.10 through 3.14 on all three operating systems.

Actual connectivity and IP availability depend on the operating system, network configuration, VPN, proxy, firewall, and internet provider.

## Project Structure

```text
kaktekus-ip/
├── .github/
│   └── workflows/
│       ├── tests.yml
│       ├── release.yml
│       └── publish.yml
├── kaktekus_ip/
│   ├── __init__.py
│   ├── __main__.py
│   ├── cli.py
│   ├── constants.py
│   ├── diagnostics.py
│   ├── geo.py
│   ├── network.py
│   └── ui.py
├── tests/
│   ├── test_cli.py
│   ├── test_cli_extended.py
│   ├── test_diagnostics.py
│   ├── test_geo.py
│   ├── test_network.py
│   └── test_network_extended.py
├── .gitignore
├── CHANGELOG.md
├── launcher.py
├── LICENSE
├── pyproject.toml
└── README.md
```

## Development

Clone the repository:

```bash
git clone https://github.com/kaktekus871/kaktekus-ip.git
cd kaktekus-ip
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on macOS or Linux:

```bash
source .venv/bin/activate
```

Activate it on Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Install development dependencies:

```bash
python -m pip install -e ".[dev]"
```

### Code Quality

```bash
python -m ruff check .
python -m ruff format --check .
```

### Automated Tests

```bash
python -m pytest
```

### Test Coverage

```bash
python -m pytest --cov=kaktekus_ip --cov-report=term-missing
```

### Build and Validate

```bash
python -m build
python -m twine check --strict dist/*
```

## Continuous Integration

GitHub Actions workflows are configured for:

- Automated testing
- Code quality checks
- Python package builds
- Cross-platform standalone executable builds
- SHA-256 release checksums
- PyPI Trusted Publishing

## Roadmap

### Completed

- [x] Public and local IPv4 discovery
- [x] IPv6 support
- [x] Network interface inspection
- [x] Rich terminal interface
- [x] JSON output
- [x] Automated tests
- [x] Official PyPI package
- [x] GitHub Releases
- [x] Standalone executables
- [x] Dual-stack mode
- [x] Configurable timeout
- [x] IP geolocation
- [x] Network diagnostics

### Planned

- [ ] Verify automated PyPI Trusted Publishing
- [ ] Verify public IPv6 on an IPv6-enabled network
- [ ] Additional network diagnostic capabilities
- [ ] Improved standalone executable distribution
- [ ] Signed release artifacts
- [ ] Stable v1.0.0 release

## Contributing

Contributions, suggestions, and bug reports are welcome.

Please open an issue or submit a pull request.

## Links

- [GitHub Repository](https://github.com/kaktekus871/kaktekus-ip)
- [PyPI Package](https://pypi.org/project/kaktekus-ip/)
- [GitHub Releases](https://github.com/kaktekus871/kaktekus-ip/releases)
- [Issues](https://github.com/kaktekus871/kaktekus-ip/issues)
- [Changelog](CHANGELOG.md)

## License

This project is licensed under the MIT License.

See [LICENSE](LICENSE) for details.

## Author

**kaktekus**

[GitHub — kaktekus871](https://github.com/kaktekus871)

---

🌵 **Simple tools for everyday tasks.**
