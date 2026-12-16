// Ships at berth, at anchor and expected.  node ships-in-port.mjs FIHEL
import { QuayData } from "./quaydata.mjs";

const locode = (process.argv[2] ?? "SEGOT").toUpperCase();
const { calls } = await new QuayData().calls(locode);
for (const c of calls) console.log(c.status.padEnd(10), c.vessel.name.padEnd(28).slice(0, 28), c.vessel.imo ?? "-", (c.ata ?? c.eta ?? "").slice(0, 16));
