# Pitfalls that apply to every source

Lessons from running these sources in a real Home Assistant for more than a year.

## Poll slowly, and from one place

- One source, one poller. If two dashboards need the same data, let them read the same sensor.
- Match the poll to the source: yearly tables once a day or less, open data and prices every 30 to 60 minutes, weather and air every 10 to 15 minutes. Polling faster than the source updates only costs database space.
- Send a `User-Agent` (and for PDOK a `Referer`) that names your project, not your name or address.

## The 16 KB attribute limit

The recorder does not store a state whose attributes are larger than 16 KB, and logs a warning on every update. Keep attributes small:

- use `$select`, `propertyName` and `fl` to fetch only the fields you need;
- do not put long lists, counters or "last seen" times in attributes;
- split a long list over several sensors, or write it to a file.

## No data is not zero

- Write an `availability` template for every REST sensor. Without it an empty answer becomes 0 (perfect air, empty river) or the text `None`.
- Know the "no value" markers: Rijkswaterstaat `999999999`, CBS postcode tables `-99997`, RIVM negative numbers, BRO HTTP 503 during maintenance.
- An empty answer must never overwrite good data in your own cache.

## Times

- Most sources answer in UTC (`Z`), some with an offset (`+01:00`). Compare timestamps with `as_timestamp()`, not as strings, and convert to local time only for display.
- Day boundaries ("today's total") are local time: `Europe/Amsterdam`.

## Restore after restart

Trigger-based template sensors restore their state and attributes after a restart or reload. Two traps:

- A trigger on `homeassistant: start` that recomputes a list from `this.attributes` sees an empty `this` and wipes the list.
- If the last state was `unknown` or `unavailable`, Home Assistant does not restore the attributes at all. Keep accumulating lists on a sensor whose state is always a number.

## Keep the last good value

A numeric trigger sensor with `else this.state` stays `unknown` forever after one failed render. Reuse `this.state` only when it is a number; see [`examples/packages/trigger_template_pitfall.yaml`](examples/packages/trigger_template_pitfall.yaml).

## Heavy work outside Home Assistant

Large files (NDW, KNMI NetCDF, catalogue answers) belong in a small script with a time-out and a memory limit, outside the Home Assistant process. Post a few numbers to a webhook or print a small JSON for a `command_line` sensor.

## Datasets move

Government APIs get new versions, new hosts and new table ids every year. Check your endpoints once a quarter; [`tools/check_examples.py`](tools/check_examples.py) does that for the examples in this repository.
