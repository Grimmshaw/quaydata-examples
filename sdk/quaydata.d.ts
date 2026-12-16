/** Typer för https://www.quaydata.io/sdk/quaydata.mjs. Svarsscheman: /api/v1/openapi.json */
export declare const VERSION: string;
export declare class QuayDataError extends Error {
  status: number;
  code: string;
  retryAfter: number | null;
}
type Q = Record<string, string | number | boolean | string[] | null | undefined>;
// eslint-disable-next-line @typescript-eslint/no-explicit-any -- svaren beskrivs i OpenAPI-schemat
type J = Promise<any>;
export declare class QuayData {
  constructor(opts?: { apiKey?: string; baseUrl?: string; fetch?: typeof fetch; retries?: number; timeoutMs?: number });
  request(path: string, opts?: { query?: Q; body?: unknown; method?: string; raw?: boolean }): J;
  ports(query?: { region?: string; status?: "normal" | "forhojd" | "kritisk" }): J;
  port(locode: string): J;
  country(cc: string, query?: { type?: string }): J;
  weather(locode: string): J;
  brief(locode: string): J;
  berths(locode: string): J;
  calls(locode: string): J;
  history(locode: string, query?: { days?: 7 | 30 }): J;
  traffic(locode: string, query?: { days?: number; month?: string; type?: string; format?: "json" | "csv" }): J;
  visits(locode: string, query?: { days?: number }): J;
  goods(locode: string): J;
  forecast(locode: string, query?: { segment?: string; weeks?: number }): J;
  trade(query?: { type?: string }): J;
  monthlyReport(locode: string, opts?: { month?: string; lang?: "sv" | "en" }): Promise<Uint8Array>;
  ice(locode: string): J;
  draught(locode: string, query?: { days?: number }): J;
  risk(locode: string): J;
  portAlerts(locode: string): J;
  alerts(): J;
  tugs(query?: { locode?: string; cc?: string; days?: number }): J;
  sts(query?: { locode?: string; cc?: string; days?: number }): J;
  icebreakers(): J;
  theme(theme: "ice" | "shadow" | "tugs" | "bunker" | "sts" | "gas", query?: { days?: number; locode?: string }): J;
  vessel(mmsiOrImo: string, query?: { days?: number }): J;
  vesselDraught(mmsi: string, query?: { days?: number }): J;
  watch(mmsis: string[]): J;
  search(q: string): J;
  status(): J;
  ask(question: string, lang?: "sv" | "en"): J;
}
export default QuayData;
