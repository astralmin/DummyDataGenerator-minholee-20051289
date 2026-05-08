import uuid
import pytest
from generators.sample_generator import generate_samples


@pytest.mark.parametrize("count", [1, 5, 100])
def test_generates_correct_count(count):
    assert len(generate_samples(count)) == count


def test_zero_count_returns_empty():
    assert generate_samples(0) == []


def test_sample_id_is_valid_uuid():
    for sample in generate_samples(10):
        uuid.UUID(sample.sample_id)  # 유효하지 않으면 ValueError 발생


def test_all_sample_ids_are_unique():
    samples = generate_samples(100)
    ids = [s.sample_id for s in samples]
    assert len(ids) == len(set(ids))


def test_name_format():
    samples = generate_samples(5)
    for i, sample in enumerate(samples, start=1):
        assert sample.name == f"시료-{i:03d}"


def test_avg_production_time_in_range():
    for sample in generate_samples(100):
        assert 1.0 <= sample.avg_production_time <= 180.0


def test_yield_rate_in_range():
    for sample in generate_samples(100):
        assert 0.0 <= sample.yield_rate <= 100.0


def test_avg_production_time_precision():
    for sample in generate_samples(50):
        assert round(sample.avg_production_time, 1) == sample.avg_production_time


def test_yield_rate_precision():
    for sample in generate_samples(50):
        assert round(sample.yield_rate, 2) == sample.yield_rate
