from datetime import date
from calendar import monthrange
from decimal import Decimal

D = Decimal

def add_months(dt: date, months: int) -> date:
    total = dt.year * 12 + dt.month - 1 + months
    year, month0 = divmod(total, 12)
    month = month0 + 1
    return date(year, month, min(dt.day, monthrange(year, month)[1]))

def is_leap(year):
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)

def year_fraction(start: date, end: date, convention: str) -> Decimal:
    if end < start: return -year_fraction(end, start, convention)
    if end == start: return D(0)
    days = (end - start).days
    if convention == "ACT/360": return D(days) / D(360)
    if convention == "ACT/365F": return D(days) / D(365)
    if convention == "30/360-US":
        d1, d2 = start.day, end.day
        if d1 == 31: d1 = 30
        if d2 == 31 and d1 == 30: d2 = 30
        return D(360*(end.year-start.year) + 30*(end.month-start.month) + d2-d1) / D(360)
    if convention == "ACT/ACT-ISDA":
        cursor, total = start, D(0)
        while cursor < end:
            boundary = date(cursor.year + 1, 1, 1)
            stop = min(end, boundary)
            total += D((stop-cursor).days) / D(366 if is_leap(cursor.year) else 365)
            cursor = stop
        return total
    raise ValueError("Unsupported day-count convention: " + convention)

def coupon_schedule(settlement: date, maturity: date, frequency: int):
    step = 12 // frequency
    dates, current = [], maturity
    while current > settlement:
        dates.append(current)
        current = add_months(current, -step)
    return list(reversed(dates))

def coupon_period_bounds(settlement: date, maturity: date, frequency: int):
    step = 12 // frequency
    following = maturity
    while following > settlement:
        previous = add_months(following, -step)
        if previous <= settlement: return previous, following
        following = previous
    raise ValueError("Could not determine coupon period")
