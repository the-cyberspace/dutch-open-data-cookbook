# PDOK: buildings, addresses and neighbourhoods

PDOK publishes the Dutch base registers (BAG, BRT, BRK, CBS boundaries and many more) as open APIs.

| | |
| --- | --- |
| Endpoints | BAG OGC API `https://api.pdok.nl/kadaster/bag/ogc/v2` · Locatieserver `https://api.pdok.nl/bzk/locatieserver/search/v3_1/` · catalogue `https://api.pdok.nl/index.json` |
| Key | none |
| Licence | BAG: Public Domain Mark 1.0 (link `rel=license` on the API landing page). The newer Location API: CC BY 4.0. Check the landing page of each API you use, `?f=json` lists the licence link. |
| Limits | no rate limit, but PDOK asks every client to send a `Referer` header |
| Update frequency | BAG daily, boundaries yearly: poll once a day or less |

## Example

[`examples/packages/pdok_bag.yaml`](../examples/packages/pdok_bag.yaml) gives the construction year of the building at your home location and the neighbourhood code (`buurtcode`) that the CBS and RIVM recipes need.

Both requests use `zone.home`, so nothing about your address ends up in the YAML.

## Pitfalls

- The BAG `pand` bounding box query returns every building that *touches* the box. Keep the box small (about 10 m) and use `limit=1`, or check `bouwjaar` of several results.
- The Locatieserver is being succeeded by the Location API (`/kadaster/location-api/v1`, needs `adres[version]=1`). The Locatieserver still works; plan the move.
- PDOK retires datasets with notice (for example the old ROR flood WMS in 2025). Subscribe to the PDOK news page and check your endpoints once a quarter.
- Some old catalogue (NGR) records point to services that no longer exist. A 404 from `service.pdok.nl` is usually a retired service, not an outage.
