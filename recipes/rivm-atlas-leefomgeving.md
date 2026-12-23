# RIVM Atlas Leefomgeving: living environment per neighbourhood

The Atlas Leefomgeving shows maps about health and the living environment. Many of its layers are available as WFS from RIVM, with figures per neighbourhood and municipality (noise annoyance, satisfaction with green space, windturbines, drinking water taps ...).

| | |
| --- | --- |
| Endpoint | `https://data.rivm.nl/geo/alo/wfs` (WFS 2.0, `outputFormat=application/json`) |
| Key | none |
| Licence | per layer; the Atlas layers in the Nationaal Georegister are Public Domain Mark 1.0 or CC0 1.0. Check the metadata of the layer you use. |
| Update frequency | survey layers every few years: poll once a day at most |

## Example

[`examples/packages/cbs_rivm.yaml`](../examples/packages/cbs_rivm.yaml): share of residents seriously annoyed by road traffic noise in your neighbourhood (survey 2024).

## Pitfalls

- Filter on the server with `CQL_FILTER=buurtcode='BU…'` and `count=1`; without a filter you download every neighbourhood of the country.
- Use `propertyName=` for the fields you need.
- In the 2024 survey layers all neighbourhood fields are in the same table: every `_bu_` layer returns the same row. One request is enough.
- Negative values mean "too few respondents" or "no data".
- Layer names carry a date (`rivm_20251201_…`). A new edition is a new name; the old one disappears after a while.
