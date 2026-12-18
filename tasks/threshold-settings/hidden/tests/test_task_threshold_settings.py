from datetime import UTC, datetime

from job.settings import Settings
from job.soil import Reading, alerts, threshold

T0 = datetime(2026, 6, 1, tzinfo=UTC)


def test_settings_read_the_levels_from_the_environment(monkeypatch):
    monkeypatch.setenv("JOB_SOIL_THRESHOLDS", '{"corn": 31.5}')
    assert Settings().soil_thresholds == {"corn": 31.5}


def test_none_by_default(monkeypatch):
    monkeypatch.delenv("JOB_SOIL_THRESHOLDS", raising=False)
    assert Settings().soil_thresholds == {}


def test_overrides_apply_only_to_their_crops():
    assert threshold("corn", {"corn": 10.0}) == 10.0
    assert threshold("wheat", {"corn": 10.0}) == 18.0
    assert threshold("corn") == 25.0


def test_alerts_use_the_overrides():
    rs = [Reading("a", "corn", T0, 20.0)]
    assert alerts(rs, {"corn": 15.0}) == [] and len(alerts(rs)) == 1
