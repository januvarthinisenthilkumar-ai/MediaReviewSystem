"""Concurrent review executor tests."""

from app.concurrency.review_executor import ReviewExecutor


def test_executor_runs_tasks_concurrently():
    executor = ReviewExecutor(max_workers=2)

    try:
        results = executor.map(lambda value: value * 2, [1, 2, 3, 4])
    finally:
        executor.shutdown(wait=True)

    assert results == [2, 4, 6, 8]


def test_executor_submit_returns_future_result():
    executor = ReviewExecutor(max_workers=2)

    try:
        future = executor.submit(lambda a, b: a + b, 10, 5)
        result = future.result(timeout=2)
    finally:
        executor.shutdown(wait=True)

    assert result == 15
