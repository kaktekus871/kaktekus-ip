# 🌵 kaktekus IP

[![PyPI](https://img.shields.io/pypi/v/kaktekus-ip)](https://pypi.org/project/kaktekus-ip/)
[![Python](https://img.shields.io/pypi/pyversions/kaktekus-ip)](https://pypi.org/project/kaktekus-ip/)
[![Tests](https://github.com/kaktekus871/kaktekus-ip/actions/workflows/tests.yml/badge.svg)](https://github.com/kaktekus871/kaktekus-ip/actions/workflows/tests.yml)
[![License](https://img.shields.io/badge/license-MIT-green)](LICENSE)
[![Platform](https://img.shields.io/badge/platform-macOS%20%7C%20Windows%20%7C%20Linux-blue)](https://github.com/kaktekus871/kaktekus-ip)
[![Downloads](https://img.shields.io/pypi/dm/kaktekus-ip)](https://pypi.org/project/kaktekus-ip/)
[![GitHub Release](https://img.shields.io/github/v/release/kaktekus871/kaktekus-ip?include_prereleases)](https://github.com/kaktekus871/kaktekus-ip/releases)

A lightweight cross-platform CLI tool for public and local IP address detection.

No need to open websites or search through system settings. Just run `kip` in your terminal.

## Features

- Public and local IP address detection.
- IPv4 and IPv6 support.
- Network interface listing.
- Automatic fallback IP services.
- Secure HTTPS requests with certificate verification.
- Colored terminal output.
- JSON output for scripts and automation.
- Debug mode for network diagnostics.
- Cross-platform support for macOS, Windows, and Linux.
- Simple installation with pip or pipx.
- Open-source software under the MIT License.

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

All required Python dependencies are installed automatically.

## Installation

### Using pip

```bash
pip install kaktekus-ip
```

### Using pipx (recommended)

```bash
pipx install kaktekus-ip
```

Using pipx keeps the application and its dependencies isolated from other Python packages.

### Installing from source

Clone the repository:

```bash
git clone https://github.com/kaktekus871/kaktekus-ip.git
cd kaktekus-ip
```

#### macOS and Linux

```bash
python3 -m pip install .
```

#### Windows

```powershell
py -m pip install .
```

Alternatively, if you have pipx installed:

```bash
pipx install .
```

## Updating

### Using pip

```bash
pip install --upgrade kaktekus-ip
```

### Using pipx

```bash
pipx upgrade kaktekus-ip
```

## Uninstalling

### Using pip

```bash
pip uninstall kaktekus-ip
```

### Using pipx

```bash
pipx uninstall kaktekus-ip
```

## Usage

Run the following command to display your public and local IPv4 addresses:

```bash
kip
```

### Available commands

| Command | Description |
|---|---|
| `kip` | Show public and local IPv4 addresses |
| `kip -4` | Use IPv4 |
| `kip -6` | Use IPv6 |
| `kip -p` | Show public IP only |
| `kip -l` | Show local IP only |
| `kip -a` | Show network interfaces |
| `kip -a -4` | Show IPv4 interfaces |
| `kip -a -6` | Show IPv6 interfaces |
| `kip -j` | Output data as JSON |
| `kip --no-color` | Disable colored output |
| `kip --debug` | Show diagnostic information |
| `kip -v` | Show application version |
| `kip -h` | Show help |

### Command examples

Show public IPv4:

```bash
kip -p -4
```

Show public IPv6:

```bash
kip -p -6
```

Show local IPv4:

```bash
kip -l -4
```

Show all network interfaces:

```bash
kip -a
```

Show network interfaces as JSON:

```bash
kip -a --json
```

Enable IPv6 diagnostics:

```bash
kip -6 --debug
```

Disable colored output:

```bash
kip --no-color
```

Run the application as a Python module:

```bash
python -m kaktekus_ip
```

## JSON Output

JSON output is useful for scripts, automation, and integration with other applications.

```bash
kip --json
```

Example output:

```json
{
  "version": 4,
  "public_ip": "203.0.113.42",
  "local_ip": "192.168.1.105"
}
```

Unavailable IP addresses are represented as `null`.

Diagnostic messages are written to stderr and do not interfere with JSON output.

## Exit Codes

| Code | Description |
|---|---|
| `0` | Requested operation completed successfully |
| `1` | One or more requested IP addresses or interfaces are unavailable |
| `2` | Invalid command-line arguments |

## VPN and IPv6

When using a VPN, the public IP address may belong to the VPN server.

The local IP address is determined by the operating system's selected network route and may belong to a virtual network interface.

Public IPv6 detection requires working IPv6 connectivity.

An unavailable public IPv6 address does not necessarily indicate an application error.

## Privacy

Public IP detection uses external HTTPS services:

- [ipify](https://www.ipify.org/)
- Amazon AWS Check IP
- [icanhazip](https://icanhazip.com/)

These services receive network requests and can see the public IP address associated with the connection.

Local IP detection and network interface listing do not require requests to external IP services.

The application does not intentionally collect analytics, store IP address history, or transmit local network addresses to these services.

## Security

- Public IP detection uses HTTPS.
- SSL/TLS certificate verification is enabled.
- Responses from external IP services are validated.
- Alternative IP services are used when a request fails.

If you discover a security issue, please report it responsibly.

## Dependencies

| Dependency | Purpose |
|---|---|
| [certifi](https://pypi.org/project/certifi/) | Trusted SSL/TLS certificates |
| [psutil](https://pypi.org/project/psutil/) | Network interface information |
| [rich](https://pypi.org/project/rich/) | Terminal formatting and colors |

## Platform Support

| Platform | Status |
|---|---|
| macOS | Tested locally and via GitHub Actions |
| Windows | Tested via GitHub Actions |
| Linux | Tested via GitHub Actions |

Automated tests cover Python versions 3.10 through 3.14.

## Project Structure

```text
kaktekus-ip/
├── .github/
│   └── workflows/
│       └── tests.yml
├── kaktekus_ip/
│   ├── __init__.py
│   ├── __main__.py
│   ├── cli.py
│   ├── network.py
│   └── ui.py
├── tests/
│   ├── test_cli.py
│   └── test_network.py
├── .gitignore
├── CHANGELOG.md
├── LICENSE
├── README.md
└── pyproject.toml
```

## Development

Clone the repository:

```bash
git clone https://github.com/kaktekus871/kaktekus-ip.git
cd kaktekus-ip
```

Install the project with development dependencies:

```bash
python -m pip install -e ".[dev]"
```

### Run tests

```bash
python -m pytest
```

### Check code quality

```bash
python -m ruff check .
```

### Automatically fix linting issues

```bash
python -m ruff check --fix .
```

### Format code

```bash
python -m ruff format .
```

### Check test coverage

```bash
python -m pytest --cov=kaktekus_ip --cov-report=term-missing
```

### Build the package

```bash
python -m build
```

### Validate the package

```bash
python -m twine check --strict dist/*
```

## Continuous Integration

The project uses GitHub Actions for automated testing.

The CI workflow includes:

- Cross-platform testing.
- Multiple Python versions.
- Code quality checks with Ruff.
- Automated tests with pytest.
- Test coverage checks.
- CLI installation verification.
- Python package building.

View the latest results on the [GitHub Actions page](https://github.com/kaktekus871/kaktekus-ip/actions).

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
- [x] Automated tests
- [x] Code quality checks
- [x] Cross-platform CI verification
- [x] Python package building
- [x] GitHub publication
- [x] TestPyPI publication
- [x] Official PyPI publication
- [x] GitHub Releases
- [x] Standalone macOS ARM64 executable
- [x] Standalone macOS x64 executable
- [x] Standalone Windows executable
- [x] Standalone Linux executable
- [ ] Real-world public IPv6 verification
- [ ] Trusted Publishing
- [ ] Automated release pipeline
- [ ] Stable v1.0.0 release

## Contributing

Contributions, bug reports, and feature suggestions are welcome.

1. Fork the repository.
2. Create a feature branch.
3. Make your changes.
4. Run tests and code quality checks.
5. Submit a pull request.

Report bugs or request features through [GitHub Issues](https://github.com/kaktekus871/kaktekus-ip/issues).

## Project Links

- [GitHub Repository](https://github.com/kaktekus871/kaktekus-ip)
- [PyPI](https://pypi.org/project/kaktekus-ip/)
- [TestPyPI](https://test.pypi.org/project/kaktekus-ip/)
- [GitHub Actions](https://github.com/kaktekus871/kaktekus-ip/actions)
- [GitHub Releases](https://github.com/kaktekus871/kaktekus-ip/releases)
- [Issue Tracker](https://github.com/kaktekus871/kaktekus-ip/issues)

## Changelog

See [CHANGELOG.md](CHANGELOG.md) for the complete version history.

## License

This project is open-source software licensed under the [MIT License](LICENSE).

Copyright © 2026 kaktekus.

## Author

Developed by **[kaktekus](https://github.com/kaktekus871)** 🌵

---

**🌵 kaktekus IP**

*Simple tools for everyday tasks.*
