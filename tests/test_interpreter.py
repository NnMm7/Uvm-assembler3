"""Unit tests for UVM interpreter stage 3."""

import os
import tempfile
import unittest

from src.encoder import encode_program
from src.interpreter import run_program
from src.memory import Memory
from src.parser import parse_file
from src.command import Command

class TestInterpreterBasic(unittest.TestCase):
    """Tests for LOAD, READ, WRITE execution."""

    def _run(self, commands, prefill=None):
        """Encode commands, load into memory, run, return memory."""
        data = encode_program(commands)
        mem = Memory()
        mem.load_code(bytes(data))
        if prefill:
            for addr, value in prefill.items():
                mem.write_data(addr, value)
        run_program(mem)
        return mem

    def test_load_constant(self):
        """LOAD writes constant into register."""
        cmds = [Command("LOAD", {"B": 3, "C": 99})]
        mem = self._run(cmds)
        self.assertEqual(mem.read_register(3), 99)

    def test_read_from_memory(self):
        """READ copies data memory into register."""
        cmds = [
            Command("LOAD", {"B": 0, "C": 10}),
            Command("READ", {"B": 0, "C": 1}),
        ]
        mem = self._run(cmds, prefill={10: 555})
        self.assertEqual(mem.read_register(1), 555)

    def test_write_to_memory(self):
        """WRITE stores register into data memory."""
        cmds = [
            Command("LOAD", {"B": 0, "C": 777}),
            Command("LOAD", {"B": 1, "C": 0}),
            Command("WRITE", {"B": 0, "C": 5, "D": 1}),
        ]
        mem = self._run(cmds)
        self.assertEqual(mem.read_data(5), 777)

    def test_write_with_offset(self):
        """WRITE adds offset C to base register D."""
        cmds = [
            Command("LOAD", {"B": 0, "C": 888}),
            Command("LOAD", {"B": 1, "C": 100}),
            Command("WRITE", {"B": 0, "C": 7, "D": 1}),
        ]
        mem = self._run(cmds)
        self.assertEqual(mem.read_data(107), 888)

class TestCopyArrayProgram(unittest.TestCase):
    """End-to-end test for copy_array.csv program."""

    def test_copy_three_elements(self):
        """Program copies 3 elements from 10..12 to 20..22."""
        path = os.path.join(
            os.path.dirname(__file__), "test_data", "copy_array.csv"
        )
        commands = parse_file(path)
        data = encode_program(commands)
        mem = Memory()
        mem.load_code(bytes(data))
        mem.write_data(10, 111)
        mem.write_data(11, 222)
        mem.write_data(12, 333)
        run_program(mem)
        self.assertEqual(mem.read_data(20), 111)
        self.assertEqual(mem.read_data(21), 222)
        self.assertEqual(mem.read_data(22), 333)

if __name__ == "__main__":
    unittest.main()
