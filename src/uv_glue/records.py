from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable, List


@dataclass(frozen=True)
class Record:
    """Simple record structure for transformation examples."""

    id: str
    value: float


class RecordTransformer:
    """Transform and filter record collections."""

    def __init__(self, min_value: float = 0.0) -> None:
        self.min_value = min_value

    def filter(self, records: Iterable[Record]) -> List[Record]:
        return [record for record in records if record.value >= self.min_value]

    def scale(self, records: Iterable[Record], factor: float) -> List[Record]:
        return [Record(record.id, record.value * factor) for record in records]
