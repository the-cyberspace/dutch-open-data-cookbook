# KNMI Data Platform: weather observations, radar and warnings

The KNMI Data Platform serves almost all KNMI datasets as files (NetCDF, HDF5, text) through one Open Data API.

| | |
| --- | --- |
| Endpoint | `https://api.dataplatform.knmi.nl/open-data/v1/datasets/<dataset>/versions/<version>/files` |
| Key | yes: a free personal key, or the public anonymous key listed on developer.dataplatform.knmi.nl (valid until a fixed date, then replaced) |
| Licence | CC BY 4.0 for the open datasets (shown on each dataset page) |
| Limits | anonymous key: 50 requests per minute and 3000 per hour, **shared by all users**; personal key: higher |
| Update frequency | depends on the dataset: 10-minute observations every 10 minutes, radar every 5 minutes |

## Example

[`examples/packages/knmi.yaml`](../examples/packages/knmi.yaml) shows the time of the newest 10-minute observation file. That is a useful freshness check, but Home Assistant cannot read the NetCDF file itself.

For values in Home Assistant, use an integration that already parses KNMI data (for example the built-in weather integrations or a Marketplace integration that reads KNMI files), or a small script outside Home Assistant that downloads the file, reads it with `netCDF4`/`xarray`, and posts a few numbers to a webhook (see the pattern in [PITFALLS.md](../PITFALLS.md)).

## Pitfalls

- **Datasets move.** `Actuele10mindataKNMIstations` version 2 stopped in October 2025; the 10-minute observations now live in `10-minute-in-situ-meteorological-observations` version 1.0. The old dataset still answers, with old files, and no error.
- Ask for `orderBy=created&sorting=desc&maxKeys=1` to get the newest file only.
- Never put a key in a dashboard or a public repository; use `!secret`.
- The anonymous key is shared by everyone. When it is busy you get HTTP 429; use your own key for anything that runs often.
