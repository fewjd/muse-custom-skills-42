#!/usr/bin/env python3
"""Search Openverse images/audio without an API key (stdlib only).

Anonymous use is rate-limited by Openverse. Every result carries its own
license: always check `license`/`license_version`/`attribution` per item
before using it, especially for commercial work (DANSE 单色).
"""
import argparse
import json
import sys
import urllib.parse
import urllib.request

API = "https://api.openverse.org/v1"


def search(kind: str, query: str, page_size: int, license_type: str | None,
           licenses: str | None) -> dict:
    params = {"q": query, "page_size": page_size, "filter_dead": "false"}
    if license_type:
        params["license_type"] = license_type
    if licenses:
        params["license"] = licenses
    url = f"{API}/{kind}/?{urllib.parse.urlencode(params)}"
    req = urllib.request.Request(url, headers={"User-Agent": "Muse-local-skill/1.0"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.load(resp)


def main() -> int:
    ap = argparse.ArgumentParser(description="Openverse free media search (no API key)")
    ap.add_argument("query", help="search keywords, English works best")
    ap.add_argument("--kind", choices=["images", "audio"], default="images")
    ap.add_argument("--page-size", type=int, default=10)
    ap.add_argument("--license-type", choices=["commercial", "modification", "all"],
                    default="commercial",
                    help="default commercial; still verify each item's license")
    ap.add_argument("--license", default=None,
                    help="comma list e.g. cc0,pdm,by (safest for shop use: cc0,pdm)")
    ap.add_argument("--json", action="store_true", help="raw JSON output")
    args = ap.parse_args()

    data = search(args.kind, args.query,
                  min(max(args.page_size, 1), 50),
                  None if args.license_type == "all" else args.license_type,
                  args.license)
    if args.json:
        print(json.dumps(data, ensure_ascii=False, indent=2))
        return 0
    print(f"total={data.get('result_count')} returned={len(data.get('results', []))}")
    for r in data.get("results", []):
        print(f"- {r.get('title')!r} license={r.get('license')} {r.get('license_version') or ''}"
              f" creator={r.get('creator')!r}")
        print(f"  file: {r.get('url')}")
        print(f"  page: {r.get('foreign_landing_url')}")
        if r.get("attribution"):
            print(f"  attribution: {r['attribution']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
