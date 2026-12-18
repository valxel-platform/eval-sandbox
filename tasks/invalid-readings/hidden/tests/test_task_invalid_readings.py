from datetime import UTC, datetime, timedelta

from job.soil import Reading, alerts, invalid, valid

T0 = datetime(2026, 6, 1, tzinfo=UTC)


def r(field, hours, moisture):
    return Reading(field, "corn", T0 + timedelta(hours=hours), moisture)


def test_the_bounds_are_included():
    assert valid(r("a", 0, 0)) and valid(r("a", 0, 100)) and not valid(r("a", 0, -0.1)) and not valid(r("a", 0, 100.1))


def test_invalid_keeps_input_order():
    rs = [r("a", 1, 120), r("b", 0, 50), r("c", 0, -3)]
    assert invalid(rs) == [rs[0], rs[2]]


def test_a_negative_reading_is_not_an_alert():
    assert alerts([r("a", 0, -5)]) == []


def test_the_latest_valid_reading_counts():
    assert [a.field_id for a in alerts([r("a", 0, 10), r("a", 1, 140)])] == ["a"]
    assert alerts([r("a", 0, 10), r("a", 1, 40), r("a", 2, -1)]) == []
