"""CLI entry point for UVM assembler."""

import argparse
import os
import sys
from typing import List

from src.command import Command
from src.encoder import encode_program
from src.parser import parse_file

def _build_parser() -> argparse.ArgumentParser:
    """Create argument parser for the CLI."""
    parser = argparse.ArgumentParser(
        prog="uvm-assembler",
        description="Assembler for UVM variant 15",
    )
    parser.add_argument(
        "--input", "-i", required=True, help="Path to CSV program file"
    )
    parser.add_argument(
        "--output", "-o", required=True, help="Path to output binary file"
    )
    parser.add_argument(
        "--test", action="store_true", help="Print fields and values"
    )
    return parser

def _print_test(commands: List[Command], data: List[int]) -> None:
    """Print intermediate representation and encoded bytes."""
    for cmd in commands:
        print(cmd)
    print("Encoded bytes:")
    print(", ".join(f"0x{b:02X}" for b in data))

def main(argv=None) -> int:
    """Run assembler CLI."""
    parser = _build_parser()
    args = parser.parse_args(argv)
    commands = parse_file(args.input)
    data = encode_program(commands)
    with open(args.output, "wb") as handle:
        handle.write(bytes(data))
    if args.test:
        _print_test(commands, data)
    print(f"Output size: {os.path.getsize(args.output)} bytes")
    return 0

if __name__ == "__main__":
    sys.exit(main())