import csv
from datetime import date
from decimal import Decimal
from .models import Bond

def load_bonds(path):
    bonds = []
    with open(path, newline="", encoding="utf-8-sig") as f:
        for line, row in enumerate(csv.DictReader(f), start=2):
            try:
                opt = lambda key: Decimal(row[key]) if row.get(key, "").strip() else None
                bonds.append(Bond(
                    bond_id=row["bond_id"].strip(),
                    face_value=Decimal(row["face_value"]),
                    coupon_rate=Decimal(row["coupon_rate"]),
                    maturity_date=date.fromisoformat(row["maturity_date"]),
                    settlement_date=date.fromisoformat(row["settlement_date"]),
                    frequency=int(row["frequency"]), day_count=row["day_count"].strip(),
                    yield_rate=Decimal(row["yield_rate"]), base_price=opt("base_price"),
                    base_demand=opt("base_demand"), elasticity=opt("elasticity")))
            except Exception as exc:
                raise ValueError(f"Invalid CSV row {line}: {exc}") from exc
    return bonds
