import json
import sys
from unittest.mock import patch

import pytest

from kaktekus_ip import __version__
from kaktekus_ip.cli import main


def run_cli(*args):
    with patch.object(sys, "argv", ["kip", *args]):
        return main()


def test_version(capsys):
    with pytest.raises(SystemExit) as error:
        run_cli("--version")

    assert error.value.code == 0
    assert __version__ in capsys.readouterr().out


def test_help(capsys):
    with pytest.raises(SystemExit) as error:
        run_cli("--help")

    assert error.value.code == 0
    assert "--public" in capsys.readouterr().out


def test_public_ip(capsys):
    with patch(
        "kaktekus_ip.cli.get_public_ip",
        return_value="203.0.113.42",
    ):
        assert run_cli("-p") == 0

    assert capsys.readouterr().out.strip() == "203.0.113.42"


def test_local_ip(capsys):
    with patch(
        "kaktekus_ip.cli.get_local_ip",
        return_value="192.168.1.105",
    ):
        assert run_cli("-l") == 0

    assert capsys.readouterr().out.strip() == "192.168.1.105"


def test_unavailable_ip(capsys):
    with patch(
        "kaktekus_ip.cli.get_public_ip",
        return_value=None,
    ):
        assert run_cli("-p") == 1

    assert capsys.readouterr().out.strip() == "Unavailable"


def test_json_output(capsys):
    with (
        patch(
            "kaktekus_ip.cli.get_public_ip",
            return_value="203.0.113.42",
        ),
        patch(
            "kaktekus_ip.cli.get_local_ip",
            return_value="192.168.1.105",
        ),
    ):
        assert run_cli("--json") == 0

    data = json.loads(capsys.readouterr().out)

    assert data == {
        "version": 4,
        "public_ip": "203.0.113.42",
        "local_ip": "192.168.1.105",
    }


def test_ipv6_unavailable_json(capsys):
    with (
        patch(
            "kaktekus_ip.cli.get_public_ip",
            return_value=None,
        ),
        patch(
            "kaktekus_ip.cli.get_local_ip",
            return_value="2001:db8::105",
        ),
    ):
        assert run_cli("-6", "--json") == 1

    data = json.loads(capsys.readouterr().out)

    assert data["version"] == 6
    assert data["public_ip"] is None
    assert data["local_ip"] == "2001:db8::105"


def test_ipv6_argument():
    with patch(
        "kaktekus_ip.cli.get_public_ip",
        return_value="2001:db8::42",
    ) as mock:
        assert run_cli("-p", "-6") == 0

        mock.assert_called_once_with(6, 3.0)


def test_no_color(capsys):
    with (
        patch(
            "kaktekus_ip.cli.get_public_ip",
            return_value="203.0.113.42",
        ),
        patch(
            "kaktekus_ip.cli.get_local_ip",
            return_value="192.168.1.105",
        ),
    ):
        assert run_cli("--no-color") == 0

    output = capsys.readouterr().out

    assert "\x1b[" not in output
    assert "203.0.113.42" in output


@pytest.mark.parametrize(
    "args",
    [
        ("-4", "-6"),
        ("-p", "-l"),
        ("--unknown",),
    ],
)
def test_invalid_arguments(args):
    with pytest.raises(SystemExit) as error:
        run_cli(*args)

    assert error.value.code == 2
