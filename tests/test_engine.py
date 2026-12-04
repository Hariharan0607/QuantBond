from datetime import date
from decimal import Decimal as D
from src.models import Bond
from src.conventions import year_fraction, coupon_schedule
from src.pricing import price_bond, yield_to_maturity, dirty_price_amount
from src.engine import estimate_demand

def bond():
    return Bond("TEST", D("1000"), D("0.06"), date(2028,12,31), date(2026,12,31),
                2, "ACT/ACT-ISDA", D("0.05"), D("100"), D("1000"), D("-1.2"))

def test_act_365():
    assert year_fraction(date(2025,1,1), date(2026,1,1), "ACT/365F") == D(1)

def test_schedule_ends_at_maturity():
    dates = coupon_schedule(date(2026,1,1), date(2028,12,31), 2)
    assert dates[-1] == date(2028,12,31)
    assert all(a < b for a,b in zip(dates, dates[1:]))

def test_price_components_reconcile():
    r = price_bond(bond())
    assert r["dirty_price"] == r["clean_price"] + r["accrued_interest"]

def test_price_yield_round_trip():
    b = bond()
    clean = price_bond(b)["clean_price"]
    assert abs(yield_to_maturity(b, clean)-b.yield_rate) < D("0.00001")

def test_negative_elasticity():
    assert estimate_demand(D(1000),D(100),D(110),D(-1)) < D(1000)

def test_price_falls_when_yield_rises():
    b = bond()
    assert dirty_price_amount(b,D("0.04")) > dirty_price_amount(b,D("0.06"))
