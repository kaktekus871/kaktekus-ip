# Changelog

## [0.6.0] - 2026-12-20

### Network Intelligence Update

### Added

- Public IP geolocation with country, region, city, ISP, organization, ASN, and timezone information.
- Network diagnostics for DNS, TCP, HTTPS, IPv4, and IPv6 connectivity.
- HTTPS response status and response time measurement.
- Concurrent IPv4 and IPv6 discovery.
- Configurable network operation timeout.
- New `--info` (`-i`) command.
- New `--check` (`-c`) command.
- New `--dual` (`-d`) command.
- New `--timeout` (`-t`) argument.
- JSON output for all new operating modes.
- Centralized application constants.
- Extended automated tests for networking, geolocation, diagnostics, and CLI functionality.
- PyPI Trusted Publishing workflow configuration.

### Changed

- Refactored the network core.
- Improved SSL context management with caching.
- Improved network error handling.
- Extended command-line argument validation.
- Unified Rich terminal output formatting.
- Updated project documentation.
- Improved test coverage.

### Security

- Added validation of public unicast IP addresses before geolocation requests.
- Added geolocation response size limits.
- Added validation of IP addresses returned by the geolocation provider.
- Preserved HTTPS certificate verification.

### Compatibility

- Maintained existing CLI commands and JSON output structures.
- Maintained Python 3.10+ support.
- Maintained macOS, Windows, and Linux support.
- No additional runtime dependencies.

## [0.5.0]

### Added
- Automated network tests.
- Automated CLI tests.
- Cross-platform GitHub Actions workflow.
- Code quality checks with Ruff.
- Development dependencies.
- Package build verification.

## [0.4.0]

### Added
- Colored terminal output.
- JSON output.
- Debug mode.
- No-color mode.
- Dedicated UI module.

## [0.3.0]

### Added
- IPv6 support.
- Network interface listing.
- IPv4 and IPv6 filtering.

## [0.2.0]

### Added
- Command-line arguments.
- SSL certificate support.
- Fallback IP services.
- IP address validation.
- Modular package structure.

## [0.1.0]

### Added
- Public IPv4 detection.
- Local IPv4 detection.
- Cross-platform CLI command.
