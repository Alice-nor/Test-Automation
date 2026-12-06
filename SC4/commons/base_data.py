from dataclasses import dataclass
from enum import Enum


class DialogType(Enum):
    SUCCESS = "success"
    ERROR = "error"


@dataclass
class DialogResult:
    type: DialogType
    text: str

