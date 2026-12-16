// Longest anchorage waits in Nordic ports this week.  node waiting-times.mjs [2026-v51]
import { QuayData } from "./quaydata.mjs";

const qd = new QuayData({ apiKey: process.env.QUAYDATA_API_KEY });
const data = await qd.request("/indices/waiting", { query: { week: process.argv[2] } });
const rows = data.rows.filter((r) => r.visits >= 3).sort((a, b) => b.medianH - a.medianH).slice(0, 15);
console.log(`Anchorage waiting time, ${data.week}${data.partial ? " (in progress)" : ""}`);
console.table(rows.map((r) => ({ port: r.locode, visits: r.visits, medianH: r.medianH, p80H: r.p80H, shipHours: r.shipHours, vsNormal: r.vsNormalPct == null ? "–" : `${r.vsNormalPct} %` })));
console.log("Source: QuayData (CC BY 4.0), https://www.quaydata.io/en/waiting-times");
