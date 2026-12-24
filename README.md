# Dutch open data cookbook

**Recipes for using Dutch government open data in Home Assistant.**

[![CI](https://github.com/the-cyberspace/dutch-open-data-cookbook/actions/workflows/ci.yml/badge.svg)](https://github.com/the-cyberspace/dutch-open-data-cookbook/actions/workflows/ci.yml)
[![Content: CC BY 4.0](https://img.shields.io/badge/content-CC%20BY%204.0-lightgrey.svg)](LICENSE)
[![Code: MIT](https://img.shields.io/badge/code-MIT-blue.svg)](LICENSE-CODE)

The Netherlands publishes a lot of useful data for free: building years, air quality, river levels, groundwater, neighbourhood statistics, bridge openings. This cookbook shows per source which endpoint to use, under which licence, a working Home Assistant example, and the traps we ran into.

Every example reads your location from `zone.home`, so no address or coordinates are in the YAML. Every REST example is fetched and rendered against the live source in CI.

## What's inside

| Recipe | Source | What you get | Licence |
| --- | --- | --- | --- |
| [PDOK](recipes/pdok.md) | Kadaster / PDOK | construction year of your building, neighbourhood code | Public Domain Mark / CC BY 4.0 |
| [Luchtmeetnet](recipes/luchtmeetnet.md) | RIVM and partners | air quality index for your location | CC BY 4.0 (RIVM dataset) |
| [KNMI](recipes/knmi.md) | KNMI Data Platform | weather observation files, freshness check | CC BY 4.0 |
| [Rijkswaterstaat](recipes/rijkswaterstaat.md) | Rijkswaterstaat | water level of rivers and the coast | CC0 1.0 |
| [CBS](recipes/cbs.md) | CBS StatLine | neighbourhood figures | CC BY 4.0 |
| [RIVM Atlas Leefomgeving](recipes/rivm-atlas-leefomgeving.md) | RIVM | noise annoyance and more per neighbourhood | Public Domain Mark / CC0 |
| [BRO groundwater](recipes/bro-groundwater.md) | BRO | groundwater level of a nearby well | CC0 1.0 |
| [NDW](recipes/ndw.md) | NDW | bridge openings near you | open data, see recipe |
| [Water boards](recipes/water-boards.md) | waterschappen | regional water levels (advice only) | differs per dataset, see recipe |

- [PITFALLS.md](PITFALLS.md): what applies to every source (polling, the 16 KB attribute limit, "no data is not zero", time zones, restore after restart).
- [examples/packages](examples/packages): one Home Assistant package per source. Copy the file into your `packages` folder.
- [tools/check_examples.py](tools/check_examples.py): fetches every REST example and renders its templates.

## How to use a recipe

1. Turn on packages in `configuration.yaml` if you have not already:

   ```yaml
   homeassistant:
     packages: !include_dir_named packages
   ```

2. Copy the package you want from `examples/packages` into your `packages` folder.
3. Check the configuration (**Developer tools** > **YAML** > **Check configuration**) and restart Home Assistant.

## Data sources and attribution

Each recipe names the publisher and the licence as stated by the source, with the date we checked it. Licences can change: check the source before you republish data. When a licence asks for attribution (CC BY), credit the publisher in your dashboard or app.

This project is not affiliated with any of the organisations mentioned.

## Languages

The recipes are in English. A short Dutch summary is below.

### Nederlands

Dit kookboek laat per Nederlandse open-databron (PDOK, KNMI, Luchtmeetnet, Rijkswaterstaat, CBS, RIVM, BRO, NDW, waterschappen) zien welk endpoint je gebruikt, onder welke licentie, met een werkend Home Assistant-voorbeeld en de valkuilen die we tegenkwamen. De voorbeelden lezen je locatie uit `zone.home`; er staan geen adressen of sleutels in.

## Contributing

New ideas and extensions are always welcome. Open a [feature request](https://github.com/the-cyberspace/dutch-open-data-cookbook/issues/new?template=feature_request.yml) and describe what you would like to see. A new recipe needs a working example, the licence as stated by the source, and the pitfalls you found.

## Licence

Text and recipes: [CC BY 4.0](LICENSE). Code and YAML examples: [MIT](LICENSE-CODE).
