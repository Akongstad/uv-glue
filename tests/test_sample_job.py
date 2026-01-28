from glue_jobs.sample_job import transform_payload


def test_transform_payload() -> None:
    payload = [
        {"id": "a1", "value": 1.5},
        {"id": "b2", "value": 0.4},
    ]

    result = transform_payload(payload, min_value=1.0, factor=10.0)
    assert result == [{"id": "a1", "value": 15.0}]
