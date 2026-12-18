"""XML dumper for UVM data memory."""

from typing import List

from src.memory import Memory

XML_HEADER = '<?xml version="1.0" encoding="UTF-8"?>'
INDENT = "  "

def _collect_cells(memory: Memory, start: int, end: int) -> List[str]:
    """Collect XML cell lines for memory range [start, end]."""
    lines: List[str] = []
    for addr in range(start, end + 1):
        value = memory.read_data(addr)
        lines.append(
            f'{INDENT}<cell address="{addr}" value="{value}"/>'
        )
    return lines

def dump_memory_xml(
    path: str,
    memory: Memory,
    start: int,
    end: int,
) -> None:
    """Write data memory range [start, end] to XML file."""
    lines: List[str] = [XML_HEADER, "<memory>"]
    lines.extend(_collect_cells(memory, start, end))
    lines.append("</memory>")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write("\n".join(lines) + "\n")
