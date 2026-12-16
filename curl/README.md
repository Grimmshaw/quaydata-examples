# curl

```bash
KEY="x-api-key: $QUAYDATA_API_KEY"   # optional

# Anchorage waiting time per port this week
curl -s -H "$KEY" "https://www.quaydata.io/api/v1/indices/waiting" | jq '.rows[] | {locode, medianH, visits, vsNormalPct}'

# Ships in Helsinki right now (from the port's vessel list)
curl -s -H "$KEY" "https://www.quaydata.io/api/v1/ports/FIHEL/calls" | jq '.calls[] | {status, name: .vessel.name, imo: .vessel.imo}'

# Calls in Gothenburg last 30 days, by operator
curl -s -H "$KEY" "https://www.quaydata.io/api/v1/ports/SEGOT/traffic?days=30" | jq '.operators[:10]'

# Vessel profile: sanctions, name changes, port visits
curl -s -H "$KEY" "https://www.quaydata.io/api/v1/vessels/9305556/profile" | jq '{name, risk, identities}'

# Ice restrictions in the Gulf of Bothnia
curl -s -H "$KEY" "https://www.quaydata.io/api/v1/themes/ice" | jq '.'

# Search a port or vessel
curl -s "https://www.quaydata.io/api/v1/search?q=kotka" | jq '.'
```

The full list of endpoints is in the [OpenAPI description](https://www.quaydata.io/api/v1/openapi.json).
