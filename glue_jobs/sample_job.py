from __future__ import annotations

import json
from typing import Iterable, List

from uv_glue import Record, RecordTransformer


def transform_payload(payload: Iterable[dict], min_value: float, factor: float) -> List[dict]:
    records = [Record(str(item["id"]), float(item["value"])) for item in payload]
    transformer = RecordTransformer(min_value=min_value)
    filtered = transformer.filter(records)
    scaled = transformer.scale(filtered, factor)
    return [{"id": record.id, "value": record.value} for record in scaled]


def main() -> None:
    example_payload = [
        {"id": "a1", "value": 1.5},
        {"id": "b2", "value": 0.4},
    ]
    result = transform_payload(example_payload, min_value=1.0, factor=10.0)
    print(json.dumps(result))


if __name__ == "__main__":
    main()
