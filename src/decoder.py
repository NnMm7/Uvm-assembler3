"""Decoder: 4-byte machine code back to field dictionary."""

from typing import Dict, List

OPCODE_LOAD = 53
OPCODE_READ = 29
OPCODE_WRITE = 48
OPCODE_SHR = 34

BYTE_MASK = 0xFF
SHIFT_BYTE_1 = 8
SHIFT_BYTE_2 = 16
SHIFT_BYTE_3 = 24
BITS_6 = 6
BITS_5 = 5
BITS_12 = 12
BITS_23 = 23
BITS_10 = 10

WORD_SIZE = 4

def decode_bytes(data: List[int]) -> Dict[str, int]:
    """Decode 4 bytes (little-endian) into field dictionary."""
    if len(data) != WORD_SIZE:
        raise ValueError(f"Expected {WORD_SIZE} bytes, got {len(data)}")
    word = (
        data[0]
        | (data[1] << SHIFT_BYTE_1)
        | (data[2] << SHIFT_BYTE_2)
        | (data[3] << SHIFT_BYTE_3)
    )
    opcode = word & 0x3F
    b_val = (word >> BITS_6) & 0x1F
    c_val = (word >> (BITS_6 + BITS_5)) & 0xFFF
    d_val = (word >> BITS_23) & 0x1F
    result: Dict[str, int] = {"A": opcode}
    if opcode in (OPCODE_LOAD,):
        result["B"] = b_val
        result["C"] = c_val & 0xFF
    elif opcode in (OPCODE_READ,):
        result["B"] = b_val
        result["C"] = c_val & 0x1F
    elif opcode in (OPCODE_WRITE,):
        result["B"] = b_val
        result["C"] = c_val & 0xFFF
        result["D"] = d_val
    elif opcode in (OPCODE_SHR,):
        result["B"] = b_val
        result["C"] = c_val
    else:
        raise ValueError(f"Unknown opcode: {opcode}")
    return result