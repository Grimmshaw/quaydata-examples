"""Check vessels against the EU, UK and OFAC sanctions lists, with name and flag history.

    python sanctions_check.py 9305556 9271896
"""
import sys
from quaydata import QuayData, QuayDataError

qd = QuayData()
for imo in sys.argv[1:] or ["9305556"]:
    try:
        v = qd.vessel(imo)
    except QuayDataError as e:
        print(f"{imo}: {e.status} {e.code}")
        continue
    risk = v["risk"]
    names = " → ".join(dict.fromkeys(i["name"] for i in v["identities"])) or v["name"]
    status = ", ".join(risk["lists"]) if risk["lists"] else "not listed"
    print(f"{imo} {v['name']}: risk level {risk['level']}, sanctions: {status}{' since ' + risk['since'] if risk['since'] else ''}")
    print(f"   names: {names}")
    if risk["indicators"]:
        print(f"   indicators: {', '.join(risk['indicators'])}")
    if v["visits"]:
        last = v["visits"][0]
        print(f"   last port visit: {last['port']} {last['arrivedAt'][:10]}")
