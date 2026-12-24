# Luchtmeetnet: air quality

Luchtmeetnet is the joint air quality network of RIVM, GGD Amsterdam, DCMR and the provinces. The open API gives measured values per station and modelled values (including the air quality index LKI) for any location.

| | |
| --- | --- |
| Endpoint | `https://api.luchtmeetnet.nl/open_api/` (`/concentrations`, `/stations`, `/components`) |
| Key | none |
| Licence | The API documentation does not state a licence (checked 24 December 2026). The same measurements are registered as open data: the hourly values as CC BY 4.0 on data.overheid.nl ("Meetwaarden Landelijk Meetnet Luchtkwaliteit (RIVM); uur") and the measured concentrations per component as Public Domain Mark in the Nationaal Georegister. Follow the strictest one and credit "Luchtmeetnet / RIVM". |
| Limits | fair use: at most 100 requests per 5 minutes |
| Update frequency | hourly: poll every 30 to 60 minutes |

## Example

[`examples/packages/luchtmeetnet.yaml`](../examples/packages/luchtmeetnet.yaml): the LKI index (1 to 11) for `zone.home`.

## Pitfalls

- `/concentrations?latitude=…&longitude=…` returns **model values**, also for future hours. Pick the newest timestamp that is not in the future, as the example does.
- Values are unvalidated when they appear; the hourly figure can change later.
- During outages the API answers with an empty `data` list. Without an `availability` template the sensor shows 0, which looks like perfect air.
- `/lki` redirects; use `/concentrations?formula=LKI` instead.
- Each substance is a separate request. Five substances every 30 minutes is 10 requests per hour, well within fair use; do not poll every minute.
