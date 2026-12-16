// EU/UK/OFAC sanctions and name history per vessel.  node sanctions-check.mjs 9305556 9271896
import { QuayData } from "./quaydata.mjs";

const qd = new QuayData();
for (const imo of process.argv.slice(2).length ? process.argv.slice(2) : ["9305556"]) {
  const v = await qd.vessel(imo);
  const names = [...new Set(v.identities.map((i) => i.name))].join(" → ") || v.name;
  console.log(`${imo} ${v.name}: risk ${v.risk.level}, ${v.risk.lists.length ? v.risk.lists.join(", ") : "not listed"}; names ${names}`);
}
