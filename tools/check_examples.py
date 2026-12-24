#!/usr/bin/env python3
"""Fetch every REST and command_line example with a public test location and render its templates.

Not Home Assistant itself: a small Jinja2 shim with the few HA functions the examples use
(state_attr, states, utcnow, timedelta, as_timestamp, is_number). Home Assistant's own schema
check runs separately in CI (check_config). Exit code 1 when an example fails.

Test location: the Domtoren in Utrecht (public landmark), neighbourhood BU03440611.
"""
import glob
import json
import os
import subprocess
import sys
import urllib.request
from datetime import datetime, timedelta, timezone

import jinja2
import yaml

LAT, LON = 52.0907, 5.1214
FAKE_STATES = {"sensor.buurtcode": "BU03440611"}
SECRETS = {"knmi_api_key": os.environ.get("KNMI_API_KEY", "")}
UA = "dutch-open-data-cookbook-check"
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")


class Loader(yaml.SafeLoader):
    pass


Loader.add_constructor("!secret", lambda l, n: SECRETS.get(l.construct_scalar(n), ""))


def as_timestamp(v, default=None):
    try:
        return datetime.fromisoformat(str(v).replace("Z", "+00:00")).timestamp()
    except ValueError:
        return default


def is_number(v):
    try:
        float(v)
        return True
    except (TypeError, ValueError):
        return False


env = jinja2.Environment()
env.globals.update(
    state_attr=lambda e, a: {"latitude": LAT, "longitude": LON}.get(a) if e == "zone.home" else None,
    states=lambda e: FAKE_STATES.get(e, "unknown"),
    utcnow=lambda: datetime.now(timezone.utc), now=lambda: datetime.now(timezone.utc),
    timedelta=timedelta, as_timestamp=as_timestamp, none=None)
env.filters.update(float=lambda v, d=0.0: float(v) if is_number(v) else d, is_number=is_number)
env.tests.update(number=lambda v: isinstance(v, (int, float)) and not isinstance(v, bool))


def render(t, **kw):
    return env.from_string(t).render(**kw).strip()


def fetch(cfg):
    url = render(cfg["resource_template"]) if "resource_template" in cfg else cfg["resource"]
    url = url.replace(" ", "%20").replace("'", "%27")
    headers = {"User-Agent": UA, **{k: str(v) for k, v in (cfg.get("headers") or {}).items()}}
    data = cfg.get("payload")
    req = urllib.request.Request(url, data=data.encode() if data else None, headers=headers,
                                 method=cfg.get("method", "GET"))
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.loads(r.read())


def main():
    fails = 0
    for path in sorted(glob.glob(os.path.join(ROOT, "examples", "packages", "*.yaml"))):
        doc = yaml.load(open(path, encoding="utf-8"), Loader=Loader)
        for pkg in [doc]:  # one package per file (homeassistant: packages: !include_dir_named)
            for cfg in (pkg or {}).get("rest", []) if isinstance(pkg, dict) else []:
                hdr = cfg.get("headers") or {}
                if "Authorization" in hdr and not hdr["Authorization"]:
                    print(f"SKIP {os.path.basename(path)}: no KNMI_API_KEY set")
                    continue
                try:
                    vj = fetch(cfg)
                    for s in cfg["sensor"]:
                        ok = render(s.get("availability", "true"), value_json=vj)
                        val = render(s["value_template"], value_json=vj) if ok == "True" else "(unavailable)"
                        good = ok == "True" and val not in ("", "None")
                        fails += not good
                        print(f"{'OK  ' if good else 'FAIL'} {os.path.basename(path)} · {s['name']}: {val}")
                except Exception as e:  # report and continue with the next example
                    fails += 1
                    print(f"FAIL {os.path.basename(path)}: {type(e).__name__}: {e}")
            for cfg in (pkg or {}).get("command_line", []) if isinstance(pkg, dict) else []:
                s = cfg["sensor"]
                # Render the command like Home Assistant does and point /config/scripts/ to the examples
                cmd = render(s["command"]).replace("/config/scripts/", os.path.join(ROOT, "examples", "scripts") + "/")
                try:
                    out = subprocess.run(["sh", "-c", cmd], capture_output=True, text=True,
                                         timeout=s.get("command_timeout", 60)).stdout.strip()
                    try:
                        vj = json.loads(out)
                    except ValueError:
                        vj = None
                    val = render(s["value_template"], value=out, value_json=vj) if out else ""
                    good = val not in ("", "None")
                    fails += not good
                    print(f"{'OK  ' if good else 'FAIL'} {os.path.basename(path)} · {s['name']}: {val}")
                except Exception as e:  # report and continue with the next example
                    fails += 1
                    print(f"FAIL {os.path.basename(path)}: {type(e).__name__}: {e}")
    print(f"{fails} failure(s)")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
