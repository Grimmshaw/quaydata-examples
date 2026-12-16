# QuayData API – examples

Code examples, SDKs and MCP setup for the [QuayData](https://www.quaydata.io) API: port calls, anchorage waiting times, ships in port, operators, cargo, ice restrictions, bunkering/STS and sanctioned vessels for ports in Sweden, Finland, Norway, Denmark, Germany, the Netherlands and the UK.

- API base: `https://www.quaydata.io/api/v1` · [OpenAPI 3.1](https://www.quaydata.io/api/v1/openapi.json) · [llms.txt](https://www.quaydata.io/llms.txt)
- MCP server: `https://www.quaydata.io/api/mcp` (Streamable HTTP)
- Without a key you get 20 requests/min and 30 days of history. Keys (`qd_…`) and plans: [quaydata.io/en/pricing](https://www.quaydata.io/en/pricing). Send the key as `x-api-key` or `Authorization: Bearer`.

## Quick start

```bash
curl -s "https://www.quaydata.io/api/v1/indices/waiting" | jq '.rows[:5][] | {locode, medianH, visits}'
```

```python
from quaydata import QuayData
qd = QuayData()                      # reads QUAYDATA_API_KEY if set
print(qd.calls("FIKTK")["calls"][0])  # ships at Kotka right now
```

| Folder | What |
| --- | --- |
| [`python/`](python) | Waiting times, ships in port, vessel sanctions check, calls by operator |
| [`javascript/`](javascript) | The same in Node 18+ / Deno / Bun |
| [`curl/`](curl) | Plain HTTP examples |
| [`mcp/`](mcp) | Connect Claude, Cursor, VS Code or any MCP client |
| [`sdk/`](sdk) | Zero-dependency clients: `quaydata.py` and `quaydata.mjs` + types |

Ports are identified by [UN/LOCODE](https://unece.org/trade/cefact/unlocode-code-list-country-and-territory) (`SEGOT` Gothenburg, `FIHEL` Helsinki, `NOBGO` Bergen …). Use `search` if you don't know the code. Vessels by IMO (7 digits) or MMSI (9 digits).

## Data and licence

The figures on QuayData's public pages are [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/): credit **QuayData** and link to the page. API access and bulk extracts follow the API terms. Underlying sources (Digitraffic, Eurostat, EU MRV, OFAC/EU/UK sanctions lists and others) are listed at [quaydata.io/en/about](https://www.quaydata.io/en/about).

The code in this repository is MIT-licensed.

## På svenska

Exempel, SDK och MCP-inställning för QuayDatas API om nordiska hamnar: anlöp, väntetid på redd, fartyg i hamn, operatörer, gods, isläge, bunkring/STS och sanktionerade fartyg. Se [quaydata.io](https://www.quaydata.io) och [API och priser](https://www.quaydata.io/priser).
