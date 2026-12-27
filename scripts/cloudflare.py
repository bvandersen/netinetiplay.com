#!/usr/bin/env python3
"""The zone's free Cloudflare settings, set the same way every time. Reads the token from CLOUDFLARE_API_TOKEN.

    scripts/cloudflare.py          show what differs
    scripts/cloudflare.py --apply  set it

Bot Fight Mode is left off on purpose: on the free plan it can't be told to let a page through, and Google Play has to be
able to open the privacy policy. DDoS protection and the free managed firewall rules are always on.
"""
import json
import os
import sys
import urllib.error
import urllib.request

ZONE = "netinetiplay.com"
APPLY = "--apply" in sys.argv
SETTINGS = {
    "ssl": "strict",
    "always_use_https": "on",
    "automatic_https_rewrites": "on",
    "min_tls_version": "1.2",
    "tls_1_3": "on",
    "http3": "on",
    "brotli": "on",
    "early_hints": "on",
    "browser_check": "on",
    "email_obfuscation": "on",
    "security_header": {"strict_transport_security": {"enabled": True, "max_age": 15552000, "include_subdomains": False, "preload": False, "nosniff": True}},
}


def call(method, path, body=None):
    req = urllib.request.Request("https://api.cloudflare.com/client/v4" + path, method=method,
                                 data=None if body is None else json.dumps(body).encode(),
                                 headers={"Authorization": "Bearer " + os.environ["CLOUDFLARE_API_TOKEN"], "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return json.load(r)["result"]
    except urllib.error.HTTPError as e:
        print(f"  FAILED {method} {path}: {e.code} {e.read().decode()[:300]}")
        global failed
        failed = True
        return None


failed = False
zones = call("GET", f"/zones?name={ZONE}")
if not zones:
    sys.exit("the token can't see the zone")
z = "/zones/" + zones[0]["id"]
for name, want in SETTINGS.items():
    got = call("GET", f"{z}/settings/{name}")
    if got is None or got["value"] == want:
        print("ok      " + name if got else "?       " + name)
        continue
    print(f"differs {name}: {got['value']} -> {want}")
    if APPLY:
        call("PATCH", f"{z}/settings/{name}", {"value": want})
sec = call("GET", f"{z}/dnssec")
print("dnssec ", sec and sec["status"])
if APPLY and sec and sec["status"] == "disabled":
    call("PATCH", f"{z}/dnssec", {"status": "active"})
bots = call("GET", f"{z}/bot_management")
print("bots   ", bots and {k: bots.get(k) for k in ("fight_mode", "ai_bots_protection", "crawler_protection")})
if APPLY and bots:
    call("PUT", f"{z}/bot_management", {"ai_bots_protection": "block", "fight_mode": False})
sys.exit(failed)
