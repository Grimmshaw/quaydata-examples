"""QuayData API – Python-klient (en fil, bara standardbiblioteket, Python 3.8+).

Dokumentation: https://www.quaydata.io/api/v1/openapi.json · Nyckel: https://www.quaydata.io/konto

    from quaydata import QuayData
    qd = QuayData()                      # läser QUAYDATA_API_KEY
    t = qd.traffic("FIKTK", days=90)
    f = qd.forecast("FIHEL", segment="ropax")
    rows = qd.to_rows(qd.traffic("SEGOT", days=30, format="csv"))  # CSV kräver Pro

Med pandas: pandas.DataFrame(qd.forecast("FIKTK")["forecast"])
"""
from __future__ import annotations

import csv
import io
import json
import os
import time
import urllib.error
import urllib.parse
import urllib.request
from typing import Any, Dict, Iterable, List, Optional

__version__ = "1.0.0"
__all__ = ["QuayData", "QuayDataError"]


class QuayDataError(Exception):
    def __init__(self, status: int, code: str, message: str, retry_after: Optional[float] = None):
        super().__init__(f"{status} {code}: {message}")
        self.status = status
        self.code = code
        self.message = message
        self.retry_after = retry_after


class QuayData:
    def __init__(self, api_key: Optional[str] = None, base_url: str = "https://www.quaydata.io", retries: int = 2, timeout: float = 60.0):
        self.api_key = api_key if api_key is not None else os.environ.get("QUAYDATA_API_KEY")
        self.base_url = base_url.rstrip("/")
        self.retries = retries
        self.timeout = timeout

    # ---------- låg nivå ----------

    def request(self, path: str, query: Optional[Dict[str, Any]] = None, body: Optional[Dict[str, Any]] = None, raw: bool = False) -> Any:
        """GET (eller POST med body) mot /api/v1{path}. Försöker igen vid 429 och 5xx."""
        q = {k: (",".join(map(str, v)) if isinstance(v, (list, tuple)) else v) for k, v in (query or {}).items() if v is not None and v != ""}
        url = f"{self.base_url}/api/v1{path if path.startswith('/') else '/' + path}"
        if q:
            url += "?" + urllib.parse.urlencode(q)
        headers = {"User-Agent": f"quaydata-python/{__version__}", "Accept": "*/*" if raw else "application/json"}
        if self.api_key:
            headers["x-api-key"] = self.api_key
        data = None
        if body is not None:
            data = json.dumps(body).encode()
            headers["Content-Type"] = "application/json"
        attempt = 0
        while True:
            req = urllib.request.Request(url, data=data, headers=headers, method="POST" if data else "GET")
            try:
                with urllib.request.urlopen(req, timeout=self.timeout) as res:
                    payload = res.read()
                    if raw:
                        return payload
                    ctype = res.headers.get("Content-Type", "")
                    return json.loads(payload) if "json" in ctype else payload.decode("utf-8")
            except urllib.error.HTTPError as e:
                retry_after = _num(e.headers.get("Retry-After")) if e.headers else None
                if (e.code == 429 or e.code >= 500) and attempt < self.retries:
                    time.sleep(retry_after or 2 ** attempt)
                    attempt += 1
                    continue
                code, message = "http_error", e.reason
                try:
                    err = json.loads(e.read()).get("error", {})
                    code, message = err.get("code", code), err.get("message", message)
                except Exception:
                    pass
                raise QuayDataError(e.code, str(code), str(message), retry_after) from None

    @staticmethod
    def to_rows(csv_text: str) -> List[Dict[str, str]]:
        """CSV-svar (format="csv") → lista av dict."""
        return list(csv.DictReader(io.StringIO(csv_text)))

    # ---------- hamnar ----------

    def ports(self, region: Optional[str] = None, status: Optional[str] = None) -> Any:
        return self.request("/ports", {"region": region, "status": status})

    def port(self, locode: str) -> Any:
        return self.request(f"/ports/{_p(locode)}")

    def country(self, cc: str, type: Optional[str] = None) -> Any:
        return self.request(f"/countries/{_p(cc)}", {"type": type})

    def weather(self, locode: str) -> Any:
        return self.request(f"/ports/{_p(locode)}/weather")

    def brief(self, locode: str) -> Any:
        return self.request(f"/ports/{_p(locode)}/brief")

    def berths(self, locode: str) -> Any:
        return self.request(f"/ports/{_p(locode)}/berths")

    # ---------- trafik ----------

    def calls(self, locode: str) -> Any:
        return self.request(f"/ports/{_p(locode)}/calls")

    def history(self, locode: str, days: Optional[int] = None) -> Any:
        return self.request(f"/ports/{_p(locode)}/history", {"days": days})

    def traffic(self, locode: str, days: Optional[int] = None, month: Optional[str] = None, type: Optional[str] = None, format: Optional[str] = None) -> Any:
        return self.request(f"/ports/{_p(locode)}/traffic", {"days": days, "month": month, "type": type, "format": format})

    def visits(self, locode: str, days: Optional[int] = None) -> Any:
        return self.request(f"/ports/{_p(locode)}/visits", {"days": days})

    def goods(self, locode: str) -> Any:
        return self.request(f"/ports/{_p(locode)}/goods")

    def forecast(self, locode: str, segment: Optional[str] = None, weeks: Optional[int] = None) -> Any:
        return self.request(f"/ports/{_p(locode)}/forecast", {"segment": segment, "weeks": weeks})

    def trade(self, type: Optional[str] = None) -> Any:
        return self.request("/trade", {"type": type})

    def monthly_report(self, locode: str, month: Optional[str] = None, lang: Optional[str] = None, path: Optional[str] = None) -> bytes:
        """Månadsrapport som PDF (bytes). Senaste hela månaden är fri, övriga kräver Pro. Sparas till path om angiven."""
        pdf = self.request(f"/ports/{_p(locode)}/report", {"month": month, "lang": lang}, raw=True)
        if path:
            with open(path, "wb") as f:
                f.write(pdf)
        return pdf

    # ---------- drift och risk ----------

    def ice(self, locode: str) -> Any:
        return self.request(f"/ports/{_p(locode)}/ice")

    def draught(self, locode: str, days: Optional[int] = None) -> Any:
        return self.request(f"/ports/{_p(locode)}/draught", {"days": days})

    def risk(self, locode: str) -> Any:
        return self.request(f"/ports/{_p(locode)}/risk")

    def port_alerts(self, locode: str) -> Any:
        return self.request(f"/ports/{_p(locode)}/alerts")

    def alerts(self) -> Any:
        return self.request("/alerts")

    def tugs(self, locode: Optional[str] = None, cc: Optional[str] = None, days: Optional[int] = None) -> Any:
        return self.request("/tugs", {"locode": locode, "cc": cc, "days": days})

    def sts(self, locode: Optional[str] = None, cc: Optional[str] = None, days: Optional[int] = None) -> Any:
        return self.request("/sts", {"locode": locode, "cc": cc, "days": days})

    def icebreakers(self) -> Any:
        return self.request("/icebreakers")

    def theme(self, theme: str, days: Optional[int] = None, locode: Optional[str] = None) -> Any:
        return self.request(f"/themes/{_p(theme)}", {"days": days, "locode": locode})

    # ---------- fartyg ----------

    def vessel(self, mmsi_or_imo: str, days: Optional[int] = None) -> Any:
        return self.request(f"/vessels/{_p(mmsi_or_imo)}/profile", {"days": days})

    def vessel_draught(self, mmsi: str, days: Optional[int] = None) -> Any:
        return self.request(f"/vessels/{_p(mmsi)}/draught", {"days": days})

    def watch(self, mmsis: Iterable[str]) -> Any:
        return self.request("/vessels/watch", {"mmsi": list(mmsis)})

    # ---------- övrigt ----------

    def search(self, q: str) -> Any:
        return self.request("/search", {"q": q})

    def status(self) -> Any:
        return self.request("/status")

    def ask(self, question: str, lang: Optional[str] = None) -> Any:
        """Fråga på vanlig svenska eller engelska; besvaras ur QuayDatas data."""
        return self.request("/ask", body={"question": question, **({"lang": lang} if lang else {})})


def _p(s: str) -> str:
    return urllib.parse.quote(str(s), safe="")


def _num(v: Optional[str]) -> Optional[float]:
    try:
        return float(v) if v else None
    except ValueError:
        return None
