# BRO: groundwater levels

The Basisregistratie Ondergrond (BRO) holds all groundwater monitoring wells and their measurements.

| | |
| --- | --- |
| Endpoint | `https://publiek.broservices.nl/gm/gld/v1/seriesAsCsv/<GLD id>` (series as CSV) · well search via the PDOK OGC API `tno/bro-grondwatermonitoring-in-samenhang-karakteristieken` |
| Key | none |
| Licence | CC0 1.0 (BRO Grondwaterstandonderzoek in the Nationaal Georegister) |
| Update frequency | depends on the well owner: daily or weekly, often with a delay of one to three weeks |
| Checked | example fetched live on 24 December 2026 (HTTP 200, newest value 11 days old) |

## Example

[`examples/packages/bro_groundwater.yaml`](../examples/packages/bro_groundwater.yaml): latest level of one well in metres NAP, with a `command_line` sensor because the source is CSV.

## Finding a well

Search the PDOK OGC API collection `gm_gld` with a bounding box around your home and pick a well with a recent `research_last_date`:

```text
https://api.pdok.nl/tno/bro-grondwatermonitoring-in-samenhang-karakteristieken/ogc/v1/collections/gm_gld/items?bbox=<lon1>,<lat1>,<lon2>,<lat2>&limit=20&f=json
```

The `bro_id` of a result (`GLD…`) goes into the URL of the example.

## Pitfalls

- The level is in **metres NAP**, not depth below ground. Subtract the ground level of the well (also in the metadata) if you want depth; your own garden may be metres higher or lower.
- The newest value can be weeks old. Show the measurement date next to the value.
- The service is sometimes down for maintenance (HTTP 503). `curl -f` makes the command fail, so the sensor becomes unavailable instead of showing garbage.
- Times are milliseconds since 1970 in UTC.
