from datetime import UTC, datetime

from job.soil import Reading, alerts

T0 = datetime(2026, 6, 1, tzinfo=UTC)


def test_at_the_level_is_not_an_alert_and_just_below_is():
    assert alerts([Reading("a", "corn", T0, 25.0)]) == []
    assert len(alerts([Reading("a", "corn", T0, 24.99)])) == 1
