"""Concurrent cache misses share one InfluxDB query and its error.

Run: poetry run python -m tests.test_inflight
"""

import asyncio
import time

from api.models.measures import SensorDataSpec
from api.services import measures

SENSOR = SensorDataSpec(
    name="X",
    db_spec={
        "measurement": "m",
        "location": {"field": "loc", "value": "a"},
        "filters": {
            "field": "f",
            "measures": [{"measure": "temp", "value": "t"}],
        },
    },
)


class FakeRedis:
    async def get(self, key):
        return None

    async def set(self, key, value, ex=None):
        pass


def test_concurrent_misses_share_one_query_and_its_error():
    calls = []

    def failing_query(self, cache_key, filters):
        calls.append(cache_key)
        time.sleep(0.2)
        raise RuntimeError("influx down")

    measures.redis = FakeRedis()
    measures.MeasuresService.query_db = failing_query
    service = measures.MeasuresService()

    async def main():
        start = time.monotonic()
        results = await asyncio.gather(
            *(service.get_dataset_from_db(SENSOR) for _ in range(5)),
            return_exceptions=True,
        )
        return results, time.monotonic() - start

    results, elapsed = asyncio.run(main())
    assert len(calls) == 1, calls
    assert all(isinstance(r, RuntimeError) for r in results), results
    assert elapsed < 0.5, elapsed  # all fail together, not one by one
    assert measures._inflight == {}


if __name__ == "__main__":
    test_concurrent_misses_share_one_query_and_its_error()
    print("ok")
