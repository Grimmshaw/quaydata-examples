# SDK

Zero-dependency clients, one file each. Also served at [quaydata.io/sdk/](https://www.quaydata.io/sdk/README.md).

- `quaydata.py`: Python 3.8+, standard library only
- `quaydata.mjs` + `quaydata.d.ts`: Node 18+, Deno, Bun or the browser

Both read `QUAYDATA_API_KEY` from the environment and retry on 429 and 5xx.
