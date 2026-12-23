# Rijkswaterstaat: water levels, discharge and water temperature

Rijkswaterstaat publishes measurements and forecasts of the main rivers, lakes and the coast through the water web services (DDAPI20).

| | |
| --- | --- |
| Endpoints | `https://ddapi20-waterwebservices.rijkswaterstaat.nl/ONLINEWAARNEMINGENSERVICES/OphalenLaatsteWaarnemingen` (latest) · `…/OphalenWaarnemingen` (series) · `…/METADATASERVICES/OphalenCatalogus` (locations and quantities) |
| Key | none |
| Licence | CC0 1.0 (Rijkswaterstaat water datasets in the Nationaal Georegister, for example the Landelijk zoet en zoutwatermeetnet) |
| Method | POST with a JSON body |
| Update frequency | water level every 10 minutes: poll every 10 to 15 minutes |

## Example

[`examples/packages/rijkswaterstaat.yaml`](../examples/packages/rijkswaterstaat.yaml): latest water level at Hoek van Holland in cm above NAP.

## Pitfalls

- The old host `waterwebservices.rijkswaterstaat.nl` redirects; use the `ddapi20-` host. Location codes changed too: lower case with dots, such as `hoekvanholland` or `denhelder.veersteiger`.
- `OphalenLaatsteWaarnemingen` returns **many series** for one location and quantity, including historic records (1926, 1995 ...). Pick the newest `Tijdstip`, as the example does, and filter on `Hoedanigheid` `NAP`.
- `999999999` means "no value". Filter it out or your graph shows a spike of 10,000 km.
- Times carry an offset (`+01:00`); compare them as timestamps, not as strings.
- The catalogue answer is about 700 KB. Fetch it once to find your codes, never from a sensor.
