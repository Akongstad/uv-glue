from uv_glue import Record, RecordTransformer


def test_filter_and_scale_records() -> None:
    records = [Record("a1", 1.5), Record("b2", 0.2)]
    transformer = RecordTransformer(min_value=1.0)

    filtered = transformer.filter(records)
    assert filtered == [Record("a1", 1.5)]

    scaled = transformer.scale(filtered, factor=2.0)
    assert scaled == [Record("a1", 3.0)]
