"""Unit tests for XML memory dumper."""

import os
import tempfile
import unittest
import xml.etree.ElementTree as ET

from src.dumper import dump_memory_xml
from src.memory import Memory

class TestDumper(unittest.TestCase):
    """Tests for XML dump output."""

    def test_dump_creates_valid_xml(self):
        """Dump file is valid XML with expected root tag."""
        mem = Memory()
        mem.write_data(5, 100)
        mem.write_data(6, 200)
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "dump.xml")
            dump_memory_xml(path, mem, 5, 6)
            tree = ET.parse(path)
            root = tree.getroot()
            self.assertEqual(root.tag, "memory")
            cells = root.findall("cell")
            self.assertEqual(len(cells), 2)
            self.assertEqual(cells[0].get("address"), "5")
            self.assertEqual(cells[0].get("value"), "100")
            self.assertEqual(cells[1].get("address"), "6")
            self.assertEqual(cells[1].get("value"), "200")

    def test_dump_single_cell(self):
        """Dump range start=end produces one cell."""
        mem = Memory()
        mem.write_data(0, 42)
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "dump.xml")
            dump_memory_xml(path, mem, 0, 0)
            tree = ET.parse(path)
            cells = tree.getroot().findall("cell")
            self.assertEqual(len(cells), 1)

if __name__ == "__main__":
    unittest.main()
