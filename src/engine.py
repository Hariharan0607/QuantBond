from decimal import Decimal
from .pricing import price_bond

D = Decimal

def estimate_demand(base_demand, base_price, current_price, elasticity):
    if base_demand is None or base_price is None or elasticity is None: return None
    if base_price <= 0 or current_price <= 0: raise ValueError("Prices must be positive")
    return (base_demand * (current_price/base_price) ** elasticity).quantize(D("0.000001"))

def run_engine(bonds):
    output = []
    for bond in bonds:
        item = price_bond(bond)
        item["estimated_demand"] = estimate_demand(
            bond.base_demand, bond.base_price, item["clean_price"], bond.elasticity)
        output.append(item)
    return output
