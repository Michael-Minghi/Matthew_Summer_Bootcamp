"""Repo-health tests for our own library in src/bootcamp. Run: uv run pytest"""

import pytest

from bootcamp.mapping import Smoother, clamp, map_range
from bootcamp.osc import OscSender
from bootcamp.serial_link import ArduinoLink, format_message, parse_message


# --- mapping ----------------------------------------------------------------

def test_clamp():
    assert clamp(1.5) == 1.0
    assert clamp(-1) == 0.0
    assert clamp(5, 0, 10) == 5
    with pytest.raises(ValueError):
        clamp(1, 2, 0)


def test_map_range_basic_and_clamped():
    assert map_range(5, 0, 10) == pytest.approx(0.5)
    assert map_range(0.25, 0, 1, 0, 255) == pytest.approx(63.75)
    assert map_range(150, 0, 100) == 1.0
    assert map_range(150, 0, 100, clamp_output=False) == pytest.approx(1.5)


def test_map_range_backwards():
    assert map_range(20, 200, 20) == pytest.approx(1.0)   # near = bright
    assert map_range(200, 200, 20) == pytest.approx(0.0)


def test_map_range_rejects_empty_range():
    with pytest.raises(ValueError):
        map_range(1, 3, 3)


def test_smoother():
    s = Smoother(amount=0.5)
    assert s(10) == 10
    assert s(0) == 5
    s.reset()
    assert s(2) == 2
    with pytest.raises(ValueError):
        Smoother(1.0)


# --- osc ----------------------------------------------------------------------

def test_osc_dry_run_remembers_values():
    sender = OscSender(dry_run=True, quiet=True)
    sender.send_many({"/presence_x": 0.25, "/presence_found": True})
    assert sender.last == {"/presence_x": 0.25, "/presence_found": 1}


def test_osc_rejects_bad_messages():
    sender = OscSender(dry_run=True, quiet=True)
    with pytest.raises(ValueError):
        sender.send("presence_x", 0.5)          # missing the leading slash
    with pytest.raises(TypeError):
        sender.send("/name", "Matthew")          # only numbers in our protocol


# --- serial protocol ------------------------------------------------------------

def test_format_message():
    assert format_message("L", 127.6) == "L,128\n"
    assert format_message("s", 90) == "S,90\n"
    with pytest.raises(ValueError):
        format_message("LED", 1)


def test_parse_message():
    assert parse_message("D,87\r\n") == ("D", 87.0)
    assert parse_message("p,1023") == ("P", 1023.0)
    assert parse_message("READY") is None
    assert parse_message("D,far") is None
    assert parse_message("") is None


class FakePort:
    """Pretends to be a serial port: what we 'receive' comes from `incoming`."""

    def __init__(self, incoming: bytes) -> None:
        self.incoming = incoming
        self.written = b""

    @property
    def in_waiting(self) -> int:
        return len(self.incoming)

    def read(self, n: int) -> bytes:
        data, self.incoming = self.incoming[:n], self.incoming[n:]
        return data

    def write(self, data: bytes) -> None:
        self.written += data

    def close(self) -> None:
        pass


def test_arduino_link_reads_complete_lines_only():
    port = FakePort(b"READY\nD,87\nP,51")
    link = ArduinoLink(serial_port=port)
    assert link.read_messages() == [("D", 87.0)]   # "P,51" isn't finished yet
    port.incoming = b"2\n"
    assert link.read_messages() == [("P", 512.0)]


def test_arduino_link_sends_protocol_lines():
    port = FakePort(b"")
    with ArduinoLink(serial_port=port) as link:
        link.send("L", 255)
        link.send("S", 45.4)
    assert port.written == b"L,255\nS,45\n"


# --- camera test pattern ----------------------------------------------------------

def test_test_pattern_behaves_like_a_camera():
    from bootcamp.camera import TestPattern

    source = TestPattern(width=160, height=120, realtime=False)
    ok, frame = source.read()
    assert ok and source.isOpened()
    assert frame.shape == (120, 160, 3)
    assert frame.dtype.name == "uint8"
