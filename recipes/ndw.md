# NDW: traffic, roadworks and bridge openings

The Nationaal Dataportaal Wegverkeer (NDW) publishes live traffic data, roadworks, closures, bridge openings and charging points as files.

| | |
| --- | --- |
| Endpoint | `https://opendata.ndw.nu/` (files such as `planningsfeed_brugopeningen.xml.gz`, `trafficspeed.xml.gz`, `charging_point_locations.geojson.gz`) |
| Key | none |
| Licence | NDW offers the data as open data for free reuse, without a guarantee on availability; use is at your own risk. The NDW website itself is CC0 unless stated otherwise ([ndw.nu/copyright](https://www.ndw.nu/copyright)). The terms for the data files are on [docs.ndw.nu/algemeen/data-gebruiksvoorwaarden](https://docs.ndw.nu/algemeen/data-gebruiksvoorwaarden); read them before you republish data (that page was unreachable when we checked on 24 December 2026). |
| Format | DATEX II v3 XML, gzip; some files GeoJSON |
| Update frequency | live files every minute; planning feeds hours ahead |

## Example

[`examples/packages/ndw.yaml`](../examples/packages/ndw.yaml) with [`examples/scripts/ndw_bridge_openings.py`](../examples/scripts/ndw_bridge_openings.py): the next bridge openings within 5 km.

## Pitfalls

- The files are national: the traffic speed file is tens of MB uncompressed. **Never** load one into a REST sensor; filter outside the recorder (script or add-on) and give Home Assistant only the few rows you need.
- The feeds are gzip-compressed XML with namespaces; the REST integration cannot parse them.
- Poll the planning feeds every 15 minutes, not every minute.
