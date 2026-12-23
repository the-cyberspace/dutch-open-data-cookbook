# Water boards (waterschappen): regional water levels and pumping stations

Many water boards show their measurements on public ArcGIS dashboards. The layers behind them often answer standard ArcGIS REST queries (`…/FeatureServer/0/query?where=1=1&outFields=*&f=json`).

| | |
| --- | --- |
| Endpoint | differs per water board; look for the "Weer en water" or "Waterstanden" dashboard and open the layer URL |
| Key | usually none |
| Licence | **often not stated.** Without a licence the data is not open data, even if the layer is public. |

## Advice

- Use these layers for your own home only, with a slow poll (once an hour) and a cache.
- Do not republish the data (in a public dashboard, a repository or an app) before the water board has confirmed you may. A short e-mail usually gets a friendly answer.
- Some measurements of the bigger rivers are also in the Rijkswaterstaat services, which are CC0: prefer those when they cover your location.
- Layers move when a water board rebuilds its dashboard. Handle an empty answer as "no data".

This recipe has no example on purpose: the layer URLs differ per water board and have no stated licence.
