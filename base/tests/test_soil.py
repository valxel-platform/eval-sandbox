from datetime import UTC, datetime, timedelta

from job.soil import DEFAULT_THRESHOLD, Alert, Reading, alerts, in_window, latest, threshold

T0 = datetime(2026, 6, 1, tzinfo=UTC)


def r(field: str, hours: int, moisture: float, crop: str = "corn") -> Reading:
    return Reading(field, crop, T0 + timedelta(hours=hours), moisture)


def test_each_crop_has_its_level_and_others_the_default():
    assert threshold("corn") == 25.0
    assert threshold("barley") == DEFAULT_THRESHOLD


def test_a_window_includes_its_start_and_not_its_end():
    rs = [r("f1", 0, 30), r("f1", 1, 30), r("f1", 2, 30)]
    assert in_window(rs, T0, T0 + timedelta(hours=2)) == rs[:2]


def test_the_latest_reading_counts():
    rs = [r("f1", 2, 10), r("f1", 1, 40), r("f2", 0, 50)]
    assert latest(rs) == {"f1": rs[0], "f2": rs[2]}


def test_a_field_below_its_level_gets_an_alert():
    rs = [r("f2", 0, 24.9), r("f1", 0, 30), r("f3", 0, 19, crop="wheat")]
    assert alerts(rs) == [Alert("f2", "corn", 24.9, 25.0)]


def test_a_field_that_recovered_gets_none():
    assert alerts([r("f1", 0, 10), r("f1", 1, 40)]) == []
