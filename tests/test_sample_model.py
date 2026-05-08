import uuid
import pytest
from models.sample import Sample


@pytest.fixture
def sample():
    return Sample(
        sample_id=str(uuid.uuid4()),
        name="시료-001",
        avg_production_time=45.3,
        yield_rate=87.52,
    )


def test_to_dict_has_all_fields(sample):
    d = sample.to_dict()
    assert set(d.keys()) == {"sample_id", "name", "avg_production_time", "yield_rate"}


def test_to_dict_values_match(sample):
    d = sample.to_dict()
    assert d["name"] == sample.name
    assert d["avg_production_time"] == sample.avg_production_time
    assert d["yield_rate"] == sample.yield_rate


def test_to_dict_returns_new_object(sample):
    d1 = sample.to_dict()
    d2 = sample.to_dict()
    assert d1 is not d2
