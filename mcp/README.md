# MCP

QuayData runs a remote [Model Context Protocol](https://modelcontextprotocol.io) server:

```
https://www.quaydata.io/api/mcp
```

Transport: Streamable HTTP (stateless). An API key is optional: send it as `x-api-key` or `Authorization: Bearer qd_…`. Without one, the public limit of 20 requests/min applies.

## Tools

| Tool | What it returns |
| --- | --- |
| `search` | Ports and vessels by name, UN/LOCODE, IMO or MMSI |
| `list_ports` | All ports with current status |
| `port_traffic` | Calls against normal, by vessel type, operators and liner services |
| `port_calls` | Ships at berth, at anchor and expected, from the port's vessel list |
| `port_goods` | Quarterly cargo statistics (Eurostat / DfT) |
| `waiting_times` | Anchorage waiting time per port and week (AIS) |
| `eta_accuracy` | How often the port lists' ETA holds 6/24/48 h ahead |
| `vessel_profile` | Sanctions (EU, UK, OFAC), risk level, visits, STS, name/flag changes, ISM company |
| `sts_events` | Bunkering and ship-to-ship transfers |
| `alerts` | Queues, long waits, sanctioned ships in port, strikes, shutdowns |
| `theme` | ice / shadow / tugs / bunker / sts map modes with charts |
| `country` | Country overview |
| `ask` | Free-text question answered from QuayData's data (needs a plan) |

## Claude Desktop / Claude Code

```bash
claude mcp add --transport http quaydata https://www.quaydata.io/api/mcp --header "x-api-key: qd_your_key"
```

Or in Claude Desktop: Settings → Connectors → Add custom connector → `https://www.quaydata.io/api/mcp`.

## Cursor / VS Code / other clients

See [`mcp.json`](mcp.json):

```json
{
  "mcpServers": {
    "quaydata": {
      "url": "https://www.quaydata.io/api/mcp",
      "headers": { "x-api-key": "qd_your_key" }
    }
  }
}
```

## Test with curl

```bash
curl -s https://www.quaydata.io/api/mcp -H 'content-type: application/json' \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/call","params":{"name":"waiting_times","arguments":{}}}' | jq '.result.structuredContent.rows[:3]'
```
