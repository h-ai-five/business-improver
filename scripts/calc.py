"""Deterministic business numbers for /improve, so the model computes nothing by hand.

Rates may be given as percents (20) or fractions (0.2): any value above 1 in absolute size is a percent.

  python calc.py price <price> <unit_cost> <change>        e.g. price 4.5 1.8 20
  python calc.py cac --spend S --customers N
  python calc.py cac --cpl C --booked B --showed S --closed C
  python calc.py ltv <monthly_revenue> <gross_margin> <monthly_churn>
"""
import argparse, sys


def rate(x):
    return x / 100 if abs(x) > 1 else x


def price(price, cost, change):
    """Margin per unit before and after a price change, and the volume change that keeps gross profit equal."""
    new_price = price * (1 + rate(change))
    old_margin, new_margin = price - cost, new_price - cost
    if old_margin <= 0 or new_margin <= 0:
        raise ValueError("price must stay above unit cost before and after the change")
    return {"new_price": new_price, "old_margin": old_margin, "new_margin": new_margin,
            "breakeven_volume_change": old_margin / new_margin - 1}


def cac(spend=None, customers=None, cpl=None, booked=1, showed=1, closed=1):
    """Cost to win one customer: spend / customers, or cost per lead / (booked × showed × closed)."""
    if spend is not None and customers is not None:
        if customers <= 0:
            raise ValueError("customers must be above 0")
        return spend / customers
    if cpl is not None:
        conv = rate(booked) * rate(showed) * rate(closed)
        if conv <= 0:
            raise ValueError("booked, showed and closed rates must be above 0")
        return cpl / conv
    raise ValueError("give spend and customers, or cpl with booked/showed/closed rates")


def ltv(revenue, margin, churn):
    """Gross-profit lifetime value ≈ monthly revenue × gross margin / monthly churn."""
    if rate(churn) <= 0:
        raise ValueError("churn must be above 0")
    return revenue * rate(margin) / rate(churn)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("price"); p.add_argument("price", type=float); p.add_argument("cost", type=float); p.add_argument("change", type=float)
    c = sub.add_parser("cac")
    for f in ("spend", "customers", "cpl"):
        c.add_argument("--" + f, type=float)
    for f in ("booked", "showed", "closed"):
        c.add_argument("--" + f, type=float, default=1)
    l = sub.add_parser("ltv"); l.add_argument("revenue", type=float); l.add_argument("margin", type=float); l.add_argument("churn", type=float)
    a = ap.parse_args(argv)
    try:
        if a.cmd == "price":
            r = price(a.price, a.cost, a.change)
            print(f"new price {r['new_price']:.2f}; margin per unit {r['old_margin']:.2f} -> {r['new_margin']:.2f}; "
                  f"break-even volume change {r['breakeven_volume_change']:+.1%}")
        elif a.cmd == "cac":
            print(f"CAC {cac(a.spend, a.customers, a.cpl, a.booked, a.showed, a.closed):.2f}")
        else:
            print(f"gross-profit LTV {ltv(a.revenue, a.margin, a.churn):.2f}")
    except ValueError as e:
        sys.exit(f"error: {e}")


if __name__ == "__main__":
    main()
