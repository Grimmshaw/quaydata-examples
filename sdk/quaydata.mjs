/**
 * QuayData API – JavaScript/TypeScript-klient (ESM, inga beroenden, Node 18+, Deno, Bun och webbläsare).
 * Dokumentation: https://www.quaydata.io/api/v1/openapi.json · Nyckel: https://www.quaydata.io/konto
 *
 *   import { QuayData } from "https://www.quaydata.io/sdk/quaydata.mjs"; // eller spara filen lokalt
 *   const qd = new QuayData({ apiKey: process.env.QUAYDATA_API_KEY });
 *   const t = await qd.traffic("FIKTK", { days: 90 });
 */
export const VERSION = "1.0.0";

export class QuayDataError extends Error {
  /** @param {number} status @param {string} code @param {string} message @param {number|null} retryAfter */
  constructor(status, code, message, retryAfter = null) {
    super(`${status} ${code}: ${message}`);
    this.name = "QuayDataError";
    this.status = status;
    this.code = code;
    this.retryAfter = retryAfter;
  }
}

const enc = encodeURIComponent;

export class QuayData {
  /**
   * @param {{ apiKey?: string, baseUrl?: string, fetch?: typeof fetch, retries?: number, timeoutMs?: number }} [opts]
   */
  constructor(opts = {}) {
    const env = typeof process !== "undefined" && process.env ? process.env : {};
    this.apiKey = opts.apiKey ?? env.QUAYDATA_API_KEY ?? null;
    this.baseUrl = (opts.baseUrl ?? "https://www.quaydata.io").replace(/\/$/, "");
    this.fetch = opts.fetch ?? globalThis.fetch.bind(globalThis);
    this.retries = opts.retries ?? 2;
    this.timeoutMs = opts.timeoutMs ?? 60_000;
  }

  /** Låg nivå: GET/POST mot valfri sökväg under /api/v1. Försöker igen vid 429 och 5xx. */
  async request(path, { query, body, method, raw } = {}) {
    const url = new URL(`${this.baseUrl}/api/v1${path.startsWith("/") ? path : `/${path}`}`);
    for (const [k, v] of Object.entries(query ?? {})) if (v != null && v !== "") url.searchParams.set(k, Array.isArray(v) ? v.join(",") : String(v));
    const headers = { "User-Agent": `quaydata-js/${VERSION}`, Accept: raw ? "*/*" : "application/json" };
    if (this.apiKey) headers["x-api-key"] = this.apiKey;
    if (body) headers["Content-Type"] = "application/json";
    for (let attempt = 0; ; attempt++) {
      const res = await this.fetch(url, { method: method ?? (body ? "POST" : "GET"), headers, body: body ? JSON.stringify(body) : undefined, signal: AbortSignal.timeout(this.timeoutMs) });
      if (res.ok) {
        if (raw) return new Uint8Array(await res.arrayBuffer());
        const ct = res.headers.get("content-type") ?? "";
        return ct.includes("json") ? res.json() : res.text();
      }
      const retryAfter = Number(res.headers.get("retry-after")) || null;
      if ((res.status === 429 || res.status >= 500) && attempt < this.retries) {
        await new Promise((r) => setTimeout(r, (retryAfter ?? 2 ** attempt) * 1000));
        continue;
      }
      let code = "http_error";
      let message = res.statusText;
      try {
        const j = await res.json();
        code = j?.error?.code ?? code;
        message = j?.error?.message ?? message;
      } catch {}
      throw new QuayDataError(res.status, code, message, retryAfter);
    }
  }

  // Hamnar
  ports(query) { return this.request("/ports", { query }); }
  port(locode) { return this.request(`/ports/${enc(locode)}`); }
  country(cc, query) { return this.request(`/countries/${enc(cc)}`, { query }); }
  weather(locode) { return this.request(`/ports/${enc(locode)}/weather`); }
  brief(locode) { return this.request(`/ports/${enc(locode)}/brief`); }
  berths(locode) { return this.request(`/ports/${enc(locode)}/berths`); }

  // Trafik
  calls(locode) { return this.request(`/ports/${enc(locode)}/calls`); }
  history(locode, query) { return this.request(`/ports/${enc(locode)}/history`, { query }); }
  /** @param {{ days?: number, month?: string, type?: string, format?: "json"|"csv" }} [query] */
  traffic(locode, query) { return this.request(`/ports/${enc(locode)}/traffic`, { query }); }
  visits(locode, query) { return this.request(`/ports/${enc(locode)}/visits`, { query }); }
  goods(locode) { return this.request(`/ports/${enc(locode)}/goods`); }
  /** @param {{ segment?: string, weeks?: number }} [query] */
  forecast(locode, query) { return this.request(`/ports/${enc(locode)}/forecast`, { query }); }
  trade(query) { return this.request("/trade", { query }); }
  /** Månadsrapport som PDF (Uint8Array). Senaste hela månaden är fri, övriga kräver Pro. */
  monthlyReport(locode, { month, lang } = {}) { return this.request(`/ports/${enc(locode)}/report`, { query: { month, lang }, raw: true }); }

  // Drift och risk
  ice(locode) { return this.request(`/ports/${enc(locode)}/ice`); }
  draught(locode, query) { return this.request(`/ports/${enc(locode)}/draught`, { query }); }
  risk(locode) { return this.request(`/ports/${enc(locode)}/risk`); }
  portAlerts(locode) { return this.request(`/ports/${enc(locode)}/alerts`); }
  alerts() { return this.request("/alerts"); }
  tugs(query) { return this.request("/tugs", { query }); }
  sts(query) { return this.request("/sts", { query }); }
  icebreakers() { return this.request("/icebreakers"); }
  theme(theme, query) { return this.request(`/themes/${enc(theme)}`, { query }); }

  // Fartyg
  vessel(mmsiOrImo, query) { return this.request(`/vessels/${enc(mmsiOrImo)}/profile`, { query }); }
  vesselDraught(mmsi, query) { return this.request(`/vessels/${enc(mmsi)}/draught`, { query }); }
  /** @param {string[]} mmsis */
  watch(mmsis) { return this.request("/vessels/watch", { query: { mmsi: mmsis } }); }

  // Övrigt
  search(q) { return this.request("/search", { query: { q } }); }
  status() { return this.request("/status"); }
  /** Fråga på vanlig svenska eller engelska; besvaras ur QuayDatas data. */
  ask(question, lang) { return this.request("/ask", { body: { question, lang } }); }
}

export default QuayData;
