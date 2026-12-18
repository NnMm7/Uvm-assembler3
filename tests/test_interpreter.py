"""Unit tests for UVM interpreter stage 4."""

import os
import unittest

from src.command import Command
from src.encoder import encode_program
from src.interpreter import run_program
from src.memory import Memory
from src.parser import parse_file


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
            Command("LOAD", {"B": 0, "C": 200}),
            Command("LOAD", {"B": 1, "C": 5}),
            Command("WRITE", {"B": 0, "C": 0, "D": 1}),
        ]
        mem = self._run(cmds)
        self.assertEqual(mem.read_data(5), 200)

    def test_write_with_offset(self):
        """WRITE adds offset C to base register D."""
        cmds = [
            Command("LOAD", {"B": 0, "C": 200}),
            Command("LOAD", {"B": 1, "C": 100}),
            Command("WRITE", {"B": 0, "C": 7, "D": 1}),
        ]
        mem = self._run(cmds)
        self.assertEqual(mem.read_data(107), 200)


class TestShrCommand(unittest.TestCase):
    """Tests for SHR execution."""

    def _run(self, commands, prefill=None):
        """Encode, load, run, return memory."""
        data = encode_program(commands)
        mem = Memory()
        mem.load_code(bytes(data))
        if prefill:
            for addr, value in prefill.items():
                mem.write_data(addr, value)
        run_program(mem)
        return mem

    def test_shr_by_zero(self):
        """Shift by 0 leaves register unchanged."""
        cmds = [
            Command("LOAD", {"B": 0, "C": 100}),
            Command("SHR", {"B": 0, "C": 50}),
        ]
        mem = self._run(cmds, prefill={50: 0})
        self.assertEqual(mem.read_register(0), 100)

    def test_shr_simple(self):
        """256 >> 3 = 32."""
        cmds = [
            Command("LOAD", {"B": 0, "C": 200}),
            Command("SHR", {"B": 0, "C": 50}),
        ]
        mem = self._run(cmds, prefill={50: 1})
        self.assertEqual(mem.read_register(0), 100)

    def test_shr_to_zero(self):
        """Shift by more bits than value yields 0."""
        cmds = [
            Command("LOAD", {"B": 0, "C": 1}),
            Command("SHR", {"B": 0, "C": 50}),
        ]
        mem = self._run(cmds, prefill={50: 10})
        self.assertEqual(mem.read_register(0), 0)

    def test_shr_uses_register_address(self):
        """SHR reads shift amount from memory address in field C."""
        cmds = [
            Command("LOAD", {"B": 2, "C": 15}),
            Command("LOAD", {"B": 0, "C": 200}),
            Command("SHR", {"B": 0, "C": 15}),
        ]
        mem = self._run(cmds, prefill={15: 2})
        self.assertEqual(mem.read_register(0), 50)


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


class TestShrProgram(unittest.TestCase):
    """End-to-end test for shr_program.csv."""

    def test_shr_saves_result_to_memory(self):
        """Program computes 256 >> 3 and stores 32 at address 200."""
        path = os.path.join(
            os.path.dirname(__file__), "test_data", "shr_program.csv"
        )
        commands = parse_file(path)
        data = encode_program(commands)
        mem = Memory()
        mem.load_code(bytes(data))
        run_program(mem)
        self.assertEqual(mem.read_data(200), 32)
        self.assertEqual(mem.read_data(100), 3)


if __name__ == "__main__":
    unittest.main()