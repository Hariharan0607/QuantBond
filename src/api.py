from datetime import date
from decimal import Decimal
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from .models import Bond
from .pricing import price_bond, yield_to_maturity

app = FastAPI(title="Yubi Bond Pricing Engine", version="1.0.0")

class BondRequest(BaseModel):
    bond_id: str
    face_value: Decimal = Field(gt=0)
    coupon_rate: Decimal = Field(ge=0)
    maturity_date: date
    settlement_date: date
    frequency: int
    day_count: str
    yield_rate: Decimal

@app.get("/health")
def health(): return {"status": "ok"}

@app.post("/price")
def price(request: BondRequest):
    try:
        result = price_bond(Bond(**request.model_dump()))
        return {k: str(v) if isinstance(v, Decimal) else v for k,v in result.items()}
    except Exception as exc: raise HTTPException(status_code=400, detail=str(exc))

@app.post("/yield")
def ytm(request: BondRequest, clean_price_per_100: Decimal):
    try:
        bond = Bond(**request.model_dump())
        return {"yield_to_maturity": str(yield_to_maturity(bond, clean_price_per_100))}
    except Exception as exc: raise HTTPException(status_code=400, detail=str(exc))
