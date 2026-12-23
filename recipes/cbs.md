# CBS StatLine: figures per neighbourhood

Statistics Netherlands (CBS) publishes its tables through an OData API. The yearly "Kerncijfers wijken en buurten" table has population, housing, energy and income figures per neighbourhood.

| | |
| --- | --- |
| Endpoint | `https://opendata.cbs.nl/ODataApi/odata/<table>/TypedDataSet` |
| Key | none |
| Licence | CC BY 4.0, credit "CBS" (cbs.nl copyright page) |
| Update frequency | yearly: poll once a day at most, or once a week |

## Example

[`examples/packages/cbs_rivm.yaml`](../examples/packages/cbs_rivm.yaml): number of residents in your neighbourhood (table 85984NED, 2024), using `sensor.buurtcode` from the PDOK recipe.

## Pitfalls

- Every year is a **new table id** (2024 = 85984NED). Look the next one up in StatLine when it appears; the column names usually stay the same, the numeric suffix (`_5`, `_39`) can change.
- Use `$select` to fetch only the columns you need; a full row has more than 100 fields and goes over the 16 KB attribute limit.
- Hidden or unknown values are `null`; in the postcode tables they are `-99997`. Treat both as "no data".
- Neighbourhood codes change when municipalities merge. Read the code from the Locatieserver instead of typing it in.
