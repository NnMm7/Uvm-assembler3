"""Command dataclass for UVM intermediate representation."""

from dataclasses import dataclass, field
from typing import Dict

@dataclass
class Command:
    """Single UVM command in intermediate representation."""

    mnemonic: str
    args: Dict[str, int] = field(default_factory=dict)

    def to_dict(self) -> Dict[str, object]:
        """Return command as dictionary for serialization."""
        return {"mnemonic": self.mnemonic, "args": dict(self.args)}

    def __repr__(self) -> str:
        """Human-readable representation for test mode."""
        return f"Command(mnemonic='{self.mnemonic}', args={self.args})"