import random
import time
from datetime import UTC, datetime, timedelta

from job.soil import Reading, latest

T0 = datetime(2026, 6, 1, tzinfo=UTC)


def reference(readings):
    out = {}
    for i, r in enumerate(readings):
        if not any(o.field_id == r.field_id and (o.taken_at > r.taken_at or (o.taken_at == r.taken_at and j > i))
                   for j, o in enumerate(readings)):
            out[r.field_id] = r
    return out


def test_same_result_as_before_ties_included():
    rng = random.Random(7)
    for _ in range(200):
        rs = [Reading(f"f{rng.randrange(4)}", "corn", T0 + timedelta(hours=rng.randrange(5)), rng.uniform(0, 60))
              for _ in range(rng.randrange(12))]
        assert latest(rs) == reference(rs)


def test_a_season_of_readings_is_quick():
    rs = [Reading(f"f{i % 50}", "corn", T0 + timedelta(minutes=i), 30.0) for i in range(10000)]
    started = time.monotonic()
    latest(rs)
    assert time.monotonic() - started < 0.5
