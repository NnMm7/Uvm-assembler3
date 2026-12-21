"""Unit tests for binary writer and byte dump formatter."""

import os
import tempfile
import unittest

from src.command import Command
from src.encoder import encode_program
from src.writer import format_bytes, write_binary

class TestFormatBytes(unittest.TestCase):
    """Tests for hex dump formatter."""

    def test_single_line(self):
        """Four bytes formatted on one line."""
        result = format_bytes([0x35, 0x40, 0x01, 0x00])
        self.assertEqual(result, "0x35, 0x40, 0x01, 0x00")

    def test_two_lines(self):
        """Eight bytes split into two lines of four."""
        data = [0x35, 0x40, 0x01, 0x00, 0x1D, 0xED, 0x00, 0x00]
        result = format_bytes(data)
        lines = result.splitlines()
        self.assertEqual(len(lines), 2)
        self.assertEqual(lines[0], "0x35, 0x40, 0x01, 0x00")
        self.assertEqual(lines[1], "0x1D, 0xED, 0x00, 0x00")

    def test_empty(self):
        """Empty byte list produces empty string."""
        self.assertEqual(format_bytes([]), "")

class TestWriteBinary(unittest.TestCase):
    """Tests for binary file writer."""

    def test_write_and_size(self):
        """Written file contains exactly the given bytes."""
        data = [0x35, 0x40, 0x01, 0x00]
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "out.bin")
            size = write_binary(path, data)
            self.assertEqual(size, 4)
            with open(path, "rb") as handle:
                self.assertEqual(list(handle.read()), data)

    def test_size_matches_file(self):
        """Returned size equals actual file size on disk."""
        data = [0x01, 0x02, 0x03, 0x04, 0x05, 0x06, 0x07, 0x08]
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "out.bin")
            size = write_binary(path, data)
            self.assertEqual(size, os.path.getsize(path))

class TestSpecVectors(unittest.TestCase):
    """Full program from spec_vectors.csv yields all 4 vectors."""

    def test_all_vectors_concatenated(self):
        """Four commands encode to the 16 spec bytes in order."""
        commands = [
            Command("LOAD", {"B": 0, "C": 40}),
            Command("READ", {"B": 20, "C": 29}),
            Command("WRITE", {"B": 6, "C": 885, "D": 12}),
            Command("SHR", {"B": 20, "C": 265}),
        ]
        data = encode_program(commands)
        expected = [
            0x35, 0x40, 0x01, 0x00,
            0x1D, 0xED, 0x00, 0x00,
            0xB0, 0xA9, 0x1B, 0x06,
            0x22, 0x4D, 0x08, 0x00,
        ]
        self.assertEqual(data, expected)
        self.assertEqual(len(data), 16)

if __name__ == "__main__":
    unittest.main()
