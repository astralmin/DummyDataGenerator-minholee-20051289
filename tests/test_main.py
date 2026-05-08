import json
import pytest
from main import main


def test_stdout_is_valid_json(capfd):
    main(count=5)
    captured = capfd.readouterr()
    data = json.loads(captured.out)
    assert isinstance(data, list)
    assert len(data) == 5


def test_stdout_record_has_required_fields(capfd):
    main(count=1)
    captured = capfd.readouterr()
    record = json.loads(captured.out)[0]
    assert {"sample_id", "name", "avg_production_time", "yield_rate"} <= record.keys()


def test_file_output_creates_valid_json(tmp_path):
    out_file = tmp_path / "result.json"
    main(count=3, output_path=str(out_file))
    data = json.loads(out_file.read_text(encoding="utf-8"))
    assert len(data) == 3


def test_file_output_encoding(tmp_path):
    out_file = tmp_path / "result.json"
    main(count=1, output_path=str(out_file))
    content = out_file.read_text(encoding="utf-8")
    assert "시료-001" in content
