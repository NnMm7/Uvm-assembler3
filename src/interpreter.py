"""UVM interpreter: fetch, decode, execute loop (stage 4)."""

import argparse
import sys
from typing import Dict, List

from src.decoder import decode_bytes
from src.dumper import dump_memory_xml
from src.memory import Memory

OPCODE_LOAD = 53
OPCODE_READ = 29
OPCODE_WRITE = 48
OPCODE_SHR = 34

MAX_STEPS = 100000

def _exec_load(mem: Memory, fields: Dict[str, int]) -> None:
    """LOAD: write constant into register B."""
    mem.write_register(fields["B"], fields["C"])

def _exec_read(mem: Memory, fields: Dict[str, int]) -> None:
    """READ: read data at address in register B into register C."""
    addr = mem.read_register(fields["B"])
    value = mem.read_data(addr)
    mem.write_register(fields["C"], value)

def _exec_write(mem: Memory, fields: Dict[str, int]) -> None:
    """WRITE: store register B at address reg(D) + offset C."""
    base = mem.read_register(fields["D"])
    addr = base + fields["C"]
    value = mem.read_register(fields["B"])
    mem.write_data(addr, value)

def _exec_shr(mem: Memory, fields: Dict[str, int]) -> None:
    """SHR: register B >>= value at memory address C."""
    reg_addr = fields["B"]
    mem_addr = fields["C"]
    current = mem.read_register(reg_addr)
    shift = mem.read_data(mem_addr)
    mem.write_register(reg_addr, current >> shift)

EXECUTORS = {
    OPCODE_LOAD: _exec_load,
    OPCODE_READ: _exec_read,
    OPCODE_WRITE: _exec_write,
    OPCODE_SHR: _exec_shr,
}

def run_program(memory: Memory) -> int:
    """Execute loaded program, return number of steps."""
    pc = 0
    steps = 0
    total = memory._code_count
    while pc < total and steps < MAX_STEPS:
        word = memory.fetch_word(pc)
        fields = decode_bytes(word)
        opcode = fields["A"]
        executor = EXECUTORS.get(opcode)
        if executor is None:
            raise ValueError(f"Unknown opcode {opcode} at pc={pc}")
        executor(memory, fields)
        pc += 1
        steps += 1
    return steps

def _build_parser() -> argparse.ArgumentParser:
    """Create argument parser for interpreter CLI."""
    parser = argparse.ArgumentParser(
        prog="uvm-interpreter",
        description="Interpreter for UVM variant 15",
    )
    parser.add_argument(
        "--input", "-i", required=True, help="Path to binary program"
    )
    parser.add_argument(
        "--dump", "-d", required=True, help="Path to XML dump file"
    )
    parser.add_argument(
        "--start", "-s", type=int, required=True, help="Dump start address"
    )
    parser.add_argument(
        "--end", "-e", type=int, required=True, help="Dump end address"
    )
    return parser

def main(argv=None) -> int:
    """Run interpreter CLI: load, execute, dump memory."""
    parser = _build_parser()
    args = parser.parse_args(argv)
    with open(args.input, "rb") as handle:
        raw = handle.read()
    memory = Memory()
    memory.load_code(raw)
    steps = run_program(memory)
    dump_memory_xml(args.dump, memory, args.start, args.end)
    print(f"Executed {steps} steps")
    print(f"Dump saved: {args.dump}")
    return 0

if __name__ == "__main__":
    sys.exit(main())
