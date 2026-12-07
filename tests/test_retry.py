import pytest

from req_trace.retry import with_retry


def make_flaky(failures, exc=ConnectionError):
    calls = {"n": 0}

    def fn():
        calls["n"] += 1
        if calls["n"] <= failures:
            raise exc("boom")
        return "ok"

    return fn, calls


def test_succeeds_after_retries():
    fn, calls = make_flaky(2)
    waits = []
    assert with_retry(fn, attempts=3, base_delay=0.5, sleep=waits.append) == "ok"
    assert calls["n"] == 3
    assert waits == [0.5, 1.0]


def test_raises_after_last_attempt():
    fn, _ = make_flaky(5)
    with pytest.raises(ConnectionError):
        with_retry(fn, attempts=3, sleep=lambda s: None)


def test_does_not_retry_other_errors():
    fn, calls = make_flaky(1, exc=ValueError)
    with pytest.raises(ValueError):
        with_retry(fn, sleep=lambda s: None)
    assert calls["n"] == 1
