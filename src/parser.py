"""CSV parser for UVM assembly language."""

from typing import List

from src.command import Command

MNEMONIC_FIELDS = {
    "LOAD": ("B", "C"),
    "READ": ("B", "C"),
    "WRITE": ("B", "C", "D"),
    "SHR": ("B", "C"),
}

MIN_ARGS = 1
SPLIT_PARTS = 1

def parse_line(line: str) -> Command:
    """Parse one CSV line into a Command object."""
    parts = [p.strip() for p in line.strip().split(",") if p.strip()]
    if len(parts) < MIN_ARGS:
        raise ValueError(f"Empty command line: {line!r}")
    mnemonic = parts[0].upper()
    if mnemonic not in MNEMONIC_FIELDS:
        raise ValueError(f"Unknown mnemonic: {mnemonic}")
    fields = MNEMONIC_FIELDS[mnemonic]
    values = parts[SPLIT_PARTS:]
    if len(values) != len(fields):
        raise ValueError(
            f"Command {mnemonic} expects {len(fields)} args, "
            f"got {len(values)}"
        )
    args = {name: int(val) for name, val in zip(fields, values)}
    return Command(mnemonic=mnemonic, args=args)

def parse_file(path: str) -> List[Command]:
    """Read CSV file and return list of Command objects."""
    commands: List[Command] = []
    with open(path, "r", encoding="utf-8") as handle:
        for raw in handle:
            line = raw.strip()
            if not line or line.startswith("#"):
                continue
            commands.append(parse_line(line))
    return commands