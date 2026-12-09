import datetime

import pytest

import app


def _localize(year, month, day, hour=10, minute=0):
    tz = app.MARKET_TZ
    return tz.localize(datetime.datetime(year, month, day, hour, minute))


def test_labor_day_2026_closed(monkeypatch):
    """Labor Day 2026 (2026-09-07) should be treated as a holiday/closed."""
    dt = _localize(2026, 9, 7, 10, 0)
    monkeypatch.setattr(app, "now_local", lambda: dt)
    clock = app.market_clock()
    assert clock["is_open"] is False
    assert clock["reason"] == "holiday"


def test_2026_09_08_open(monkeypatch):
    """The next day 2026-09-08 at 10:00 should be regular session open."""
    dt = _localize(2026, 9, 8, 10, 0)
    monkeypatch.setattr(app, "now_local", lambda: dt)
    clock = app.market_clock()
    assert clock["is_open"] is True
    assert clock["reason"] == "regular_session"


def test_weekend_closed(monkeypatch):
    dt = _localize(2026, 9, 5, 10, 0)  # Saturday
    monkeypatch.setattr(app, "now_local", lambda: dt)
    clock = app.market_clock()
    assert clock["is_open"] is False
    assert clock["reason"] == "weekend"


def test_before_open_closed(monkeypatch):
    dt = _localize(2026, 9, 8, 7, 0)  # before 08:30
    monkeypatch.setattr(app, "now_local", lambda: dt)
    clock = app.market_clock()
    assert clock["is_open"] is False
    assert clock["reason"] == "before_regular_session"


def test_after_close_closed(monkeypatch):
    dt = _localize(2026, 9, 8, 16, 0)  # after 15:00
    monkeypatch.setattr(app, "now_local", lambda: dt)
    clock = app.market_clock()
    assert clock["is_open"] is False
    assert clock["reason"] == "after_regular_session"


def test_observed_fixed_date_holiday(monkeypatch):
    """When a fixed-date holiday falls on a Saturday, the previous Friday is observed.

    July 4, 2026 is a Saturday, so July 3, 2026 should be observed and closed.
    """
    dt = _localize(2026, 7, 3, 10, 0)
    monkeypatch.setattr(app, "now_local", lambda: dt)
    clock = app.market_clock()
    assert clock["is_open"] is False
    assert clock["reason"] == "holiday"


@pytest.mark.parametrize("year,month,day", [
    (2026, 11, 27), (2026, 12, 24), (2027, 11, 26),
    (2028, 7, 3), (2028, 11, 24),
])
def test_nyse_early_close_and_entry_windows(monkeypatch, year, month, day):
    monkeypatch.setattr(app, "MARKET_TZ", app.pytz.timezone("America/Chicago"))
    monkeypatch.setattr(app, "REGULAR_CLOSE_HOUR", 15)
    monkeypatch.setattr(app, "REGULAR_CLOSE_MINUTE", 0)
    monkeypatch.setattr(app, "LATE_DAY_ENTRY_CUTOFF_MINUTES", 30)
    monkeypatch.setattr(app, "CONTROLLED_PULLBACK_NO_ENTRY_LAST_MINUTES", 30)
    monkeypatch.setattr(app, "CONTROLLED_PULLBACK_MINUTES_AFTER_OPEN", 20)
    now = _localize(year, month, day, 11, 29)
    monkeypatch.setattr(app, "now_local", lambda: now)

    clock = app.market_clock()
    assert clock["is_open"]
    assert " 12:00:00 " in clock["regular_close_local"]
    assert app.minutes_to_regular_close(clock) == 31
    assert not app.late_day_cutoff_status(clock)["active"]
    assert app.controlled_pullback_window_status(clock)["active"]

    now += datetime.timedelta(minutes=1)
    clock = app.market_clock()
    assert app.late_day_cutoff_status(clock)["active"]
    pullback = app.controlled_pullback_window_status(clock)
    assert not pullback["active"] and pullback["reason"] == "too_close_to_close"

    now += datetime.timedelta(minutes=30)
    clock = app.market_clock()
    assert not clock["is_open"] and clock["reason"] == "after_regular_session"
    assert app.minutes_to_regular_close(clock) == 0


def test_early_close_uses_exchange_timezone_and_never_extends_configured_session(monkeypatch):
    monkeypatch.setattr(app, "MARKET_TZ", app.pytz.timezone("America/New_York"))
    monkeypatch.setattr(app, "now_local", lambda: _localize(2026, 12, 24, 12, 30))
    monkeypatch.setattr(app, "REGULAR_CLOSE_HOUR", 16)
    assert " 13:00:00 " in app.market_clock()["regular_close_local"]
    monkeypatch.setattr(app, "REGULAR_CLOSE_HOUR", 12)
    assert " 12:00:00 " in app.market_clock()["regular_close_local"]


@pytest.mark.parametrize("module_name,now_name", [
    ("eod_hybrid", "_tz_now"), ("risk_improvements", "_now_local"), ("risk_bootstrap", "_now"),
])
def test_standalone_report_clock_agrees_on_early_close(monkeypatch, module_name, now_name):
    from importlib import import_module

    module = import_module(module_name)
    now = _localize(2026, 12, 24, 11, 45)
    monkeypatch.setattr(module, now_name, lambda: now)
    assert module._market_clock()["minutes_to_close"] == 15
    now += datetime.timedelta(minutes=15)
    assert not module._market_clock()["is_open"]


@pytest.mark.parametrize("module_name", ["classic_signal_mode", "intraday_timing", "runner_safety"])
def test_fallback_session_clock_closes_at_exchange_boundary(monkeypatch, module_name):
    from importlib import import_module
    from types import SimpleNamespace

    module = import_module(module_name)
    now = _localize(2026, 12, 24, 11, 59)
    core = SimpleNamespace(now_local=lambda: now)
    assert module._market_clock(core)["is_open"]
    now += datetime.timedelta(minutes=1)
    assert not module._market_clock(core)["is_open"]


def test_day_before_early_close_retains_normal_session(monkeypatch):
    monkeypatch.setattr(app, "MARKET_TZ", app.pytz.timezone("America/Chicago"))
    monkeypatch.setattr(app, "REGULAR_CLOSE_HOUR", 15)
    monkeypatch.setattr(app, "REGULAR_CLOSE_MINUTE", 0)
    monkeypatch.setattr(app, "now_local", lambda: _localize(2026, 12, 23, 12, 0))
    clock = app.market_clock()
    assert clock["is_open"]
    assert app.minutes_to_regular_close(clock) == 180
