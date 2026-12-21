"""Binary writer: save encoded program and format byte dump."""

from typing import List

HEX_PREFIX = "0x"
HEX_WIDTH = 2
BYTES_PER_LINE = 4

def write_binary(path: str, data: List[int]) -> int:
    """Write byte list to binary file, return number of bytes written."""
    raw = bytes(data)
    with open(path, "wb") as handle:
        handle.write(raw)
    return len(raw)

def format_bytes(data: List[int]) -> str:
    """Format byte list as hex dump, 4 bytes per line."""
    lines: List[str] = []
    for index in range(0, len(data), BYTES_PER_LINE):
        chunk = data[index:index + BYTES_PER_LINE]
        parts = [f"{HEX_PREFIX}{value:0{HEX_WIDTH}X}" for value in chunk]
        lines.append(", ".join(parts))
    return "\n".join(lines)
