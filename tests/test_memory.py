"""Unit tests for UVM memory model."""

import unittest

from src.memory import Memory, REGISTER_COUNT, WORD_BYTES

class TestMemory(unittest.TestCase):
    """Tests for Memory class."""

    def test_data_read_write(self):
        """Write then read returns same value."""
        mem = Memory()
        mem.write_data(42, 1234)
        self.assertEqual(mem.read_data(42), 1234)

    def test_register_read_write(self):
        """Register write and read round-trip."""
        mem = Memory()
        mem.write_register(5, 777)
        self.assertEqual(mem.read_register(5), 777)

    def test_register_out_of_range(self):
        """Register index beyond count raises ValueError."""
        mem = Memory()
        with self.assertRaises(ValueError):
            mem.read_register(REGISTER_COUNT)

    def test_data_out_of_range(self):
        """Data address beyond size raises ValueError."""
        mem = Memory()
        with self.assertRaises(ValueError):
            mem.read_data(999999)

    def test_load_code_and_fetch(self):
        """load_code accepts multiple of 4 bytes and fetch returns word."""
        mem = Memory()
        raw = bytes([0x35, 0x40, 0x01, 0x00])
        count = mem.load_code(raw)
        self.assertEqual(count, 1)
        self.assertEqual(mem.fetch_word(0), [0x35, 0x40, 0x01, 0x00])

    def test_load_code_bad_size(self):
        """Non-multiple-of-4 size raises ValueError."""
        mem = Memory()
        with self.assertRaises(ValueError):
            mem.load_code(b"\x01\x02\x03")

if __name__ == "__main__":
    unittest.main()
