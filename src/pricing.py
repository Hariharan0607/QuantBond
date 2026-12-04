from decimal import Decimal, localcontext
from .conventions import year_fraction, coupon_schedule, coupon_period_bounds, add_months

D = Decimal

def decimal_power(base: Decimal, exponent: Decimal) -> Decimal:
    if base <= 0: raise ValueError("Discount base must be positive")
    return (base.ln() * exponent).exp()

def cash_flows(bond):
    coupon = bond.face_value * bond.coupon_rate / D(bond.frequency)
    result = []
    for payment_date in coupon_schedule(bond.settlement_date, bond.maturity_date, bond.frequency):
        amount = coupon + (bond.face_value if payment_date == bond.maturity_date else D(0))
        result.append((payment_date, amount))
    return result

def accrued_interest(bond):
    previous, following = coupon_period_bounds(bond.settlement_date, bond.maturity_date, bond.frequency)
    period = year_fraction(previous, following, bond.day_count)
    elapsed = year_fraction(previous, bond.settlement_date, bond.day_count)
    coupon = bond.face_value * bond.coupon_rate / D(bond.frequency)
    return D(0) if period == 0 else coupon * elapsed / period

def dirty_price_amount(bond, yield_rate=None):
    y = bond.yield_rate if yield_rate is None else D(yield_rate)
    if y <= -D(1) / D(bond.frequency): raise ValueError("Yield must be greater than -1/frequency")
    _, next_coupon = coupon_period_bounds(bond.settlement_date, bond.maturity_date, bond.frequency)
    previous_coupon = add_months(next_coupon, -(12 // bond.frequency))
    full_period = year_fraction(previous_coupon, next_coupon, bond.day_count)
    remaining = year_fraction(bond.settlement_date, next_coupon, bond.day_count)
    first_fraction = remaining / full_period
    with localcontext() as ctx:
        ctx.prec = 28
        total = D(0)
        for index, (_, amount) in enumerate(cash_flows(bond)):
            periods = first_fraction + D(index)
            factor = decimal_power(D(1) + y / D(bond.frequency), D(bond.frequency) * periods)
            total += amount / factor
        return +total

def price_bond(bond):
    dirty = dirty_price_amount(bond)
    accrued = accrued_interest(bond)
    scale = D(100) / bond.face_value
    dirty100 = (dirty * scale).quantize(D("0.000001"))
    accrued100 = (accrued * scale).quantize(D("0.000001"))
    clean100 = dirty100 - accrued100
    return {
        "bond_id": bond.bond_id,
        "dirty_price": dirty100,
        "clean_price": clean100,
        "accrued_interest": accrued100,
        "dirty_amount": dirty.quantize(D("0.000001")),
        "cash_flow_count": len(cash_flows(bond))
    }

def yield_to_maturity(bond, clean_price_per_100, tolerance=D("0.00000001"), max_iterations=200):
    target_dirty = (D(clean_price_per_100) + accrued_interest(bond)*D(100)/bond.face_value)
    target_amount = target_dirty * bond.face_value / D(100)
    low, high = -D(1)/D(bond.frequency) + D("0.000000001"), D("2")
    for _ in range(30):
        if dirty_price_amount(bond, low) >= target_amount >= dirty_price_amount(bond, high): break
        high *= 2
    else: raise ValueError("Could not bracket yield for supplied price")
    for _ in range(max_iterations):
        mid = (low+high)/D(2)
        model = dirty_price_amount(bond, mid)
        if abs(model-target_amount) <= tolerance: return mid
        if model > target_amount: low = mid
        else: high = mid
    return (low+high)/D(2)
