#!/usr/bin/env python3
"""Next bridge openings near a point, from the NDW open data feed (DATEX II v3).

Prints one small JSON object for a Home Assistant command_line sensor:
{"count": N, "next": [{"start": ISO, "end": ISO, "km": 1.2, "lat": 52.1, "lon": 5.1}, ...]}

The feed (about 120 KB gzip, more than 1500 records) is parsed here, so Home Assistant
only stores the few rows you asked for. Standard library only.
"""
import argparse
import gzip
import json
import math
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timezone

URL = "https://opendata.ndw.nu/planningsfeed_brugopeningen.xml.gz"
NS = {"sit": "http://datex2.eu/schema/3/situation", "com": "http://datex2.eu/schema/3/common",
      "loc": "http://datex2.eu/schema/3/locationReferencing"}


def km(lat1, lon1, lat2, lon2):
    p = math.pi / 180
    a = (math.sin((lat2 - lat1) * p / 2) ** 2
         + math.cos(lat1 * p) * math.cos(lat2 * p) * math.sin((lon2 - lon1) * p / 2) ** 2)
    return 12742 * math.asin(math.sqrt(a))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--lat", type=float, required=True)
    ap.add_argument("--lon", type=float, required=True)
    ap.add_argument("--radius-km", type=float, default=5)
    ap.add_argument("--max", type=int, default=5)
    a = ap.parse_args()
    req = urllib.request.Request(URL, headers={"User-Agent": "dutch-open-data-cookbook-example"})
    with urllib.request.urlopen(req, timeout=45) as r:
        root = ET.fromstring(gzip.decompress(r.read()))
    now = datetime.now(timezone.utc)
    rows = []
    for rec in root.iterfind(".//sit:situationRecord", NS):
        start = rec.findtext(".//com:overallStartTime", namespaces=NS)
        end = rec.findtext(".//com:overallEndTime", namespaces=NS)
        lat = rec.findtext(".//loc:pointCoordinates/loc:latitude", namespaces=NS)
        lon = rec.findtext(".//loc:pointCoordinates/loc:longitude", namespaces=NS)
        if not (start and lat and lon):
            continue
        t_end = datetime.fromisoformat((end or start).replace("Z", "+00:00"))
        if t_end < now:
            continue
        d = km(a.lat, a.lon, float(lat), float(lon))
        if d <= a.radius_km:
            rows.append({"start": start, "end": end, "km": round(d, 1),
                         "lat": round(float(lat), 4), "lon": round(float(lon), 4)})
    rows.sort(key=lambda x: x["start"])
    print(json.dumps({"count": len(rows), "next": rows[: a.max]}))


if __name__ == "__main__":
    main()
