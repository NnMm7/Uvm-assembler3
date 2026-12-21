"""UVM memory model: separate code and data memory."""

from typing import List

DEFAULT_CODE_SIZE = 1024
DEFAULT_DATA_SIZE = 8192
WORD_BYTES = 4
REGISTER_COUNT = 32


class Memory:
    """Separate code and data memory for UVM."""

    def __init__(
        self,
        code_size: int = DEFAULT_CODE_SIZE,
        data_size: int = DEFAULT_DATA_SIZE,
    ) -> None:
        """Allocate code and data memory arrays."""
        self.code: List[int] = [0] * code_size
        self.data: List[int] = [0] * data_size
        self.registers: List[int] = [0] * REGISTER_COUNT
        self._raw_code: bytes = b""
        self._code_count: int = 0

    def load_code(self, raw: bytes) -> int:
        """Load raw bytes into code memory, return command count."""
        if len(raw) % WORD_BYTES != 0:
            raise ValueError("Code size must be multiple of 4")
        count = len(raw) // WORD_BYTES
        if count > len(self.code):
            raise ValueError("Program too large for code memory")
        self._raw_code = raw
        self._code_count = count
        for index in range(count):
            self.code[index] = index * WORD_BYTES
        return count

    def fetch_word(self, address: int) -> List[int]:
        """Fetch 4 bytes of command at given command index."""
        if address < 0 or address >= self._code_count:
            raise ValueError(f"Code address {address} out of range")
        offset = address * WORD_BYTES
        return list(self._raw_code[offset:offset + WORD_BYTES])

    def read_data(self, address: int) -> int:
        """Read data memory at address."""
        if address < 0 or address >= len(self.data):
            raise ValueError(f"Data address {address} out of range")
        return self.data[address]

    def write_data(self, address: int, value: int) -> None:
        """Write value into data memory at address."""
        if address < 0 or address >= len(self.data):
            raise ValueError(f"Data address {address} out of range")
        self.data[address] = value

    def read_register(self, address: int) -> int:
        """Read register value at address."""
        if address < 0 or address >= REGISTER_COUNT:
            raise ValueError(f"Register {address} out of range")
        return self.registers[address]

    def write_register(self, address: int, value: int) -> None:
        """Write value into register at address."""
        if address < 0 or address >= REGISTER_COUNT:
            raise ValueError(f"Register {address} out of range")
        self.registers[address] = value