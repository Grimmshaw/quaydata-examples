"""Who calls at a port? Calls by operator and vessel type over the last N days.

    python operators.py SEGOT 30
"""
import sys
from quaydata import QuayData

locode = (sys.argv[1] if len(sys.argv) > 1 else "SEGOT").upper()
days = int(sys.argv[2]) if len(sys.argv) > 2 else 30
t = QuayData().traffic(locode, days=days)
tot = t["total"]
print(f"{locode}, last {days} days: {tot['calls']} calls (basis: {t['basis']['period']})")
for o in t["operators"][:15]:
    print(f"  {o['operator'][:40]:40} {o['calls']:5}  {', '.join(o.get('segments', []))}")
