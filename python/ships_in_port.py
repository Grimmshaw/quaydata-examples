"""Ships at berth, at anchor and expected in a port, from the port's own vessel list.

    python ships_in_port.py FIHEL
"""
import sys
from collections import Counter
from quaydata import QuayData

locode = (sys.argv[1] if len(sys.argv) > 1 else "SEGOT").upper()
calls = QuayData().calls(locode)["calls"]
by_status = Counter(c["status"] for c in calls)
print(f"{locode}: {by_status.get('AT_BERTH', 0)} at berth, {by_status.get('AT_ANCHOR', 0)} at anchor, {by_status.get('EXPECTED', 0)} expected")
for c in sorted(calls, key=lambda c: (c["status"], c.get("ata") or c.get("eta") or "")):
    v = c["vessel"]
    when = c.get("ata") or c.get("eta") or ""
    print(f"  {c['status']:10} {v['name'][:28]:28} IMO {v.get('imo') or '-':7}  {v.get('operator') or '':30.30} {when[:16]}")
