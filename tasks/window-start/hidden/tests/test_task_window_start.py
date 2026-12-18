from datetime import UTC, datetime, timedelta

from job.soil import Reading, alerts, in_window

T0 = datetime(2026, 6, 1, tzinfo=UTC)


def r(field, hours, moisture):
    return Reading(field, "corn", T0 + timedelta(hours=hours), moisture)


def test_start_included_end_excluded():
    rs = [r("a", 0, 30), r("a", 1, 30), r("a", 2, 30)]
    assert in_window(rs, T0, T0 + timedelta(hours=2)) == rs[:2]


def test_a_field_dry_at_the_start_is_alerted():
    rs = in_window([r("a", 0, 10)], T0, T0 + timedelta(hours=1))
    assert [a.field_id for a in alerts(rs)] == ["a"]
