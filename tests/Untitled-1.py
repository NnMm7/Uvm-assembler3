"""Unit tests for UVM assembler stage 1."""

import unittest

from src.command import Command
from src.decoder import decode_bytes
from src.encoder import encode_command, encode_program
from src.parser import parse_line

class TestParser(unittest.TestCase):
    """Tests for CSV parser."""

    def test_parse_load(self):
        """LOAD line parses into Command with B and C."""
        cmd = parse_line("LOAD,0,40")
        self.assertEqual(cmd.mnemonic, "LOAD")
        self.assertEqual(cmd.args, {"B": 0, "C": 40})

    def test_parse_write(self):
        """WRITE line parses into Command with B, C, D."""
        cmd = parse_line("WRITE,6,885,12")
        self.assertEqual(cmd.mnemonic, "WRITE")
        self.assertEqual(cmd.args, {"B": 6, "C": 885, "D": 12})

    def test_unknown_mnemonic(self):
        """Unknown mnemonic raises ValueError."""
        with self.assertRaises(ValueError):
            parse_line("FOO,1,2")

class TestEncoderSpec(unittest.TestCase):
    """Tests against test vectors from variant 15 specification."""

    def test_load_vector(self):
        """LOAD(53, 0, 40) -> 0x35 0x40 0x01 0x00."""
        cmd = Command("LOAD", {"B": 0, "C": 40})
        self.assertEqual(encode_command(cmd), [0x35, 0x40, 0x01, 0x00])

    def test_read_vector(self):
        """READ(29, 20, 29) -> 0x1D 0xED 0x00 0x00."""
        cmd = Command("READ", {"B": 20, "C": 29})
        self.assertEqual(encode_command(cmd), [0x1D, 0xED, 0x00, 0x00])

    def test_write_vector(self):
        """WRITE(48, 6, 885, 12) -> 0xB0 0xA9 0x1B 0x06."""
        cmd = Command("WRITE", {"B": 6, "C": 885, "D": 12})
        self.assertEqual(encode_command(cmd), [0xB0, 0xA9, 0x1B, 0x06])

    def test_shr_vector(self):
        """SHR(34, 20, 265) -> 0x22 0x4D 0x08 0x00."""
        cmd = Command("SHR", {"B": 20, "C": 265})
        self.assertEqual(encode_command(cmd), [0x22, 0x4D, 0x08, 0x00])

class TestDecoder(unittest.TestCase):
    """Round-trip tests for decoder."""

    def test_decode_load(self):
        """Decoded LOAD fields match original args."""
        decoded = decode_bytes([0x35, 0x40, 0x01, 0x00])
        self.assertEqual(decoded["A"], 53)
        self.assertEqual(decoded["B"], 0)
        self.assertEqual(decoded["C"], 40)

    def test_decode_write(self):
        """Decoded WRITE fields match original args."""
        decoded = decode_bytes([0xB0, 0xA9, 0x1B, 0x06])
        self.assertEqual(decoded["A"], 48)
        self.assertEqual(decoded["B"], 6)
        self.assertEqual(decoded["C"], 885)
        self.assertEqual(decoded["D"], 12)

    def test_encode_program(self):
        """Program of 2 commands yields 8 bytes."""
        cmds = [
            Command("LOAD", {"B": 0, "C": 40}),
            Command("READ", {"B": 20, "C": 29}),
        ]
        data = encode_program(cmds)
        self.assertEqual(len(data), 8)

if __name__ == "__main__":
    unittest.main()