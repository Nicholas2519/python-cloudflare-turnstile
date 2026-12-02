#!/usr/bin/env python3
"""Fetch a Turnstile token and print it, ready to paste into a form.

    PEAK_KEY=... python examples/turnstile_token_cli.py https://site.example/ <sitekey> [proxy]

A token lives about five minutes and is bound to its sitekey, so this prints the token only;
redeeming it is the caller's job.
"""
import os
import sys

import requests


def token(url: str, sitekey: str, proxy: str = "") -> str:
    body = {"task_type": "turnstiletask", "url": url, "sitekey": sitekey}
    if proxy:
        body["proxy"] = proxy
    r = requests.post("https://api.peak.fo/solve", json=body, timeout=120,
                      headers={"X-API-Key": os.environ["PEAK_KEY"]})
    data = r.json()
    if not data.get("success"):
        raise SystemExit(f"{data.get('error_code')}: {data.get('error')}")
    return data["data"]["token"]


def main() -> int:
    if len(sys.argv) < 3:
        print(__doc__)
        return 2
    print(token(sys.argv[1], sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else ""))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
