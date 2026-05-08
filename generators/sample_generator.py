import random
import uuid

from models.sample import Sample


def generate_samples(count: int) -> list[Sample]:
    return [_make_sample(i + 1) for i in range(count)]


def _make_sample(seq: int) -> Sample:
    return Sample(
        sample_id=str(uuid.uuid4()),
        name=f"시료-{seq:03d}",
        avg_production_time=round(random.uniform(1.0, 180.0), 1),
        yield_rate=round(random.uniform(0.0, 100.0), 2),
    )
