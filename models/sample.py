from dataclasses import dataclass, asdict


@dataclass
class Sample:
    sample_id: str
    name: str
    avg_production_time: float  # 단위: 분
    yield_rate: float           # 단위: %

    def to_dict(self) -> dict:
        return asdict(self)
