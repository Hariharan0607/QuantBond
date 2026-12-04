from dataclasses import dataclass
from datetime import date
from decimal import Decimal
from typing import Optional

@dataclass(frozen=True)
class Bond:
    bond_id: str
    face_value: Decimal
    coupon_rate: Decimal
    maturity_date: date
    settlement_date: date
    frequency: int
    day_count: str
    yield_rate: Decimal
    base_price: Optional[Decimal] = None
    base_demand: Optional[Decimal] = None
    elasticity: Optional[Decimal] = None

    def __post_init__(self):
        if not self.bond_id.strip(): raise ValueError("bond_id cannot be empty")
        if self.face_value <= 0: raise ValueError("face_value must be positive")
        if self.coupon_rate < 0: raise ValueError("coupon_rate cannot be negative")
        if self.maturity_date <= self.settlement_date:
            raise ValueError("maturity_date must be after settlement_date")
        if self.frequency not in (1, 2, 4, 12):
            raise ValueError("frequency must be 1, 2, 4, or 12")
        if self.yield_rate <= -Decimal(1) / Decimal(self.frequency):
            raise ValueError("yield must be greater than -1/frequency")
        if self.day_count not in {"ACT/ACT-ISDA", "ACT/360", "ACT/365F", "30/360-US"}:
            raise ValueError("Unsupported day-count convention")
        if self.base_price is not None and self.base_price <= 0:
            raise ValueError("base_price must be positive")
        if self.base_demand is not None and self.base_demand < 0:
            raise ValueError("base_demand cannot be negative")
