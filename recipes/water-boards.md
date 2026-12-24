# Water boards (waterschappen): regional water levels and pumping stations

Many water boards show their measurements on public ArcGIS dashboards. The layers behind them often answer standard ArcGIS REST queries (`…/FeatureServer/0/query?where=1=1&outFields=*&f=json`).

| | |
| --- | --- |
| Endpoint | differs per water board; look for the "Weer en water" or "Waterstanden" dashboard and open the layer URL |
| Key | usually none |
| Licence | **differs per dataset.** Check the licence field of the dataset in the Nationaal Georegister or on data.overheid.nl. A dashboard layer that is not in a register has no stated licence: without a licence the data is not open data, even if the layer is public. |

## What the registers say

On 24 December 2026, the 210 datasets on data.overheid.nl that match "waterschap" had these licences:

| Licence | Datasets | Example |
| --- | --- | --- |
| Public Domain Mark | 77 | water board boundaries, water storage areas (Nationaal Georegister) |
| CC0 1.0 | 69 | Brabantse Delta legger, WDODelta boundary |
| CC BY 4.0 | 25 | mostly municipal election results |
| CC BY-SA 4.0 | 5 | the shared IMWA/DAMO sets (surface water, structures) |
| unknown | 24 | for example some peil areas of a single water board |

So a water board can publish one map under CC0 and the next one without a licence. Live water levels on dashboards are usually not in a register at all.

## Advice

- Use these layers for your own home only, with a slow poll (once an hour) and a cache.
- Do not republish the data (in a public dashboard, a repository or an app) before the water board has confirmed you may. A short e-mail usually gets a friendly answer.
- Some measurements of the bigger rivers are also in the Rijkswaterstaat services, which are CC0: prefer those when they cover your location.
- Layers move when a water board rebuilds its dashboard. Handle an empty answer as "no data".

This recipe has no example on purpose: the layer URLs differ per water board, and the live measurement layers usually have no stated licence.
