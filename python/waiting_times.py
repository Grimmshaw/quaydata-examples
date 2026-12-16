"""Which Nordic ports have the longest anchorage waits this week?

    python waiting_times.py            # current ISO week
    python waiting_times.py 2026-v50   # a given week
"""
import sys
from quaydata import QuayData

qd = QuayData()
week = sys.argv[1] if len(sys.argv) > 1 else None
data = qd.request("/indices/waiting", {"week": week})
rows = sorted((r for r in data["rows"] if r["visits"] >= 3), key=lambda r: r["medianH"], reverse=True)

print(f"Anchorage waiting time, {data['week']}{' (in progress)' if data['partial'] else ''}")
print(f"{'Port':8} {'Visits':>6} {'Median h':>9} {'P80 h':>7} {'Ship-h':>7} {'vs normal':>10}")
for r in rows[:15]:
    vs = f"{r['vsNormalPct']:+d} %" if r["vsNormalPct"] is not None else "–"
    print(f"{r['locode']:8} {r['visits']:6} {r['medianH']:9.1f} {r['p80H']:7.1f} {r['shipHours']:7} {vs:>10}")
print("\nSource: QuayData (CC BY 4.0), https://www.quaydata.io/en/waiting-times")
