"""Application constants and default network settings."""

DEFAULT_TIMEOUT = 3.0

MAX_RESPONSE_SIZE = 128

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

LOCAL_IPV4_TARGET = ("8.8.8.8", 80)

LOCAL_IPV6_TARGET = (
    "2001:4860:4860::8888",
    80,
    0,
    0,
)

# IP geolocation settings
GEO_API_URL = "https://ipwho.is/"

GEO_MAX_RESPONSE_SIZE = 65536

# Network diagnostics settings
DNS_CHECK_HOST = "example.com"

HTTPS_CHECK_URL = "https://example.com/"

HTTPS_CHECK_HOST = "example.com"

HTTPS_CHECK_PORT = 443
