"""Encoder: intermediate representation to 4-byte machine code."""

from typing import List

from src.command import Command

OPCODE_LOAD = 53
OPCODE_READ = 29
OPCODE_WRITE = 48
OPCODE_SHR = 34

BYTE_MASK = 0xFF
SHIFT_BYTE_1 = 8
SHIFT_BYTE_2 = 16
SHIFT_BYTE_3 = 24
WORD_SIZE = 4
BITS_6 = 6
BITS_5 = 5
BITS_8 = 8
BITS_12 = 12
BITS_23 = 23

MAX_CONST = (1 << BITS_8) - 1
MAX_ADDR5 = (1 << BITS_5) - 1
MAX_OFFSET = (1 << BITS_12) - 1
MAX_ADDR13 = (1 << BITS_23 - BITS_6) - 1

def _check_range(value: int, low: int, high: int, name: str) -> None:
    """Validate that value lies within [low, high]."""
    if value < low or value > high:
        raise ValueError(f"Field {name}={value} out of range [{low}, {high}]")

def _pack(word: int) -> List[int]:
    """Split 32-bit word into 4 bytes (little-endian)."""
    return [
        word & BYTE_MASK,
        (word >> SHIFT_BYTE_1) & BYTE_MASK,
        (word >> SHIFT_BYTE_2) & BYTE_MASK,
        (word >> SHIFT_BYTE_3) & BYTE_MASK,
    ]

def _encode_load(args: dict) -> int:
    """Encode LOAD (A=53, B, C)."""
    b_val = args["B"]
    c_val = args["C"]
    _check_range(b_val, 0, MAX_ADDR5, "B")
    _check_range(c_val, 0, MAX_CONST, "C")
    return OPCODE_LOAD | (b_val << BITS_6) | (c_val << (BITS_6 + BITS_5))

def _encode_read(args: dict) -> int:
    """Encode READ (A=29, B, C)."""
    b_val = args["B"]
    c_val = args["C"]
    _check_range(b_val, 0, MAX_ADDR5, "B")
    _check_range(c_val, 0, MAX_ADDR5, "C")
    return OPCODE_READ | (b_val << BITS_6) | (c_val << (BITS_6 + BITS_5))

def _encode_write(args: dict) -> int:
    """Encode WRITE (A=48, B, C, D)."""
    b_val = args["B"]
    c_val = args["C"]
    d_val = args["D"]
    _check_range(b_val, 0, MAX_ADDR5, "B")
    _check_range(c_val, 0, MAX_OFFSET, "C")
    _check_range(d_val, 0, MAX_ADDR5, "D")
    word = OPCODE_WRITE | (b_val << BITS_6)
    word |= (c_val << (BITS_6 + BITS_5))
    word |= (d_val << BITS_23)
    return word

def _encode_shr(args: dict) -> int:
    """Encode SHR (A=34, B, C)."""
    b_val = args["B"]
    c_val = args["C"]
    _check_range(b_val, 0, MAX_ADDR5, "B")
    _check_range(c_val, 0, MAX_ADDR13, "C")
    return OPCODE_SHR | (b_val << BITS_6) | (c_val << (BITS_6 + BITS_5))

ENCODERS = {
    "LOAD": _encode_load,
    "READ": _encode_read,
    "WRITE": _encode_write,
    "SHR": _encode_shr,
}

def encode_command(cmd: Command) -> List[int]:
    """Encode a single Command into 4 bytes."""
    encoder = ENCODERS.get(cmd.mnemonic)
    if encoder is None:
        raise ValueError(f"Unknown mnemonic: {cmd.mnemonic}")
    word = encoder(cmd.args)
    return _pack(word)

def encode_program(commands: List[Command]) -> List[int]:
    """Encode a list of Commands into flat byte list."""
    result: List[int] = []
    for cmd in commands:
        result.extend(encode_command(cmd))
    return result