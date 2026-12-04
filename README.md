# Yubi Problem 1 — High-Precision Bond Pricing Engine

Python reference implementation for fixed-rate bullet bonds.

## Local setup (Windows PowerShell)
```powershell
cd yubi_bond_engine
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m src.main --input data/bonds.csv --output output/results.json
```
Run tests: `python -m pytest`
Run API: `uvicorn src.api:app --reload --port 8000` then open http://127.0.0.1:8000/docs.

## Docker
Install and start Docker Desktop first, then:
```powershell
docker build -t yubi-bond-engine .
docker run --rm -v "${PWD}/output:/app/output" yubi-bond-engine
```

## CSV fields
bond_id, face_value, coupon_rate, maturity_date, settlement_date, frequency,
day_count, yield_rate, base_price, base_demand, elasticity.
Rates are decimals (0.08 = 8%). Dates are YYYY-MM-DD. Frequency: 1, 2, 4, 12.
Day counts: ACT/ACT-ISDA, ACT/360, ACT/365F, 30/360-US.

## Scope and assumptions
Fixed-rate bullet bonds; principal repaid at maturity. Coupon dates generated backwards
from maturity. Yield is nominal annual yield compounded at coupon frequency. Prices are
per 100 face value; dirty price = clean price + accrued interest. Demand is estimated
using Q = Q0 * (P/P0)^elasticity.

This baseline does not implement holiday calendars, business-day adjustments, stubs,
ex-coupon rules, amortizing or floating-rate bonds, embedded options, or curve bootstrapping.
Those must be added and independently validated before production use.

## Modules
models.py validates terms; conventions.py handles day counts and schedules; pricing.py
generates cash flows, prices and solves YTM; market.py reads CSV; engine.py orchestrates;
main.py is the CLI; api.py is an optional REST API.
