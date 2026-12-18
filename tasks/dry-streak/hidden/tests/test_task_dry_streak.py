from datetime import UTC, datetime, timedelta

from job.soil import Reading, dry_streaks

T0 = datetime(2026, 6, 1, tzinfo=UTC)


def r(field, hours, moisture, crop="corn"):
    return Reading(field, crop, T0 + timedelta(hours=hours), moisture)


def test_exactly_length_counts_and_one_short_does_not():
    assert dry_streaks([r("a", h, 10) for h in range(3)]) == ["a"]
    assert dry_streaks([r("a", h, 10) for h in range(2)]) == []


def test_a_wet_reading_breaks_the_streak():
    rs = [r("a", 0, 10), r("a", 1, 10), r("a", 2, 30), r("a", 3, 10), r("a", 4, 10)]
    assert dry_streaks(rs) == []


def test_time_order_not_input_order():
    rs = [r("a", 2, 10), r("a", 0, 10), r("a", 3, 30), r("a", 1, 10)]
    assert dry_streaks(rs) == ["a"]


def test_the_level_is_the_crops_and_at_the_level_is_not_dry():
    assert dry_streaks([r("a", h, 19, crop="wheat") for h in range(3)]) == []
    assert dry_streaks([r("a", h, 25, crop="corn") for h in range(3)]) == []


def test_fields_are_sorted_and_length_is_honoured():
    rs = [r("b", h, 10) for h in range(2)] + [r("a", h, 10) for h in range(2)]
    assert dry_streaks(rs, length=2) == ["a", "b"]
