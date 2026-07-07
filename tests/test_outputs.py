from pathlib import Path


def test_report_exists():
    """The agent produced a report file."""
    assert Path("/app/report.json").exists(), "no report.json found"


def test_report_nonempty():
    """The report file is not empty."""
    assert Path("/app/report.json").stat().st_size > 0, "report.json is empty"


def test_report_valid_json():
    """The report file is valid JSON."""
    import json

    with open("/app/report.json") as f:
        try:
            json.load(f)
        except json.JSONDecodeError:
            assert False, "report.json is not valid JSON"


def test_report_contains_total_requests():
    """The report file contains the total_requests key."""
    import json

    with open("/app/report.json") as f:
        data = json.load(f)
        assert "total_requests" in data, "report.json does not contain total_requests"
        assert isinstance(data["total_requests"], int), (
            "total_requests is not an integer"
        )


def test_report_contains_unique_ips():
    """The report file contains the unique_ips key."""
    import json

    with open("/app/report.json") as f:
        data = json.load(f)
        assert "unique_ips" in data, "report.json does not contain unique_ips"
        assert isinstance(data["unique_ips"], int), "unique_ips is not an integer"


def test_report_contains_top_path():
    """The report file contains the top_path key."""
    import json

    with open("/app/report.json") as f:
        data = json.load(f)
        assert "top_path" in data, "report.json does not contain top_path"
        assert isinstance(data["top_path"], str), "top_path is not a string"
