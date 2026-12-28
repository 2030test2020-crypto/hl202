#!/usr/bin/env python3
"""Check lk233 OneDrive for a newer H3C HL202 firmware build.

Reads the baseline version from firmware-baseline.txt, compares it with the
newest version folder in the OneDrive directory, and writes results to
$GITHUB_OUTPUT (has_update, latest, baseline) for the workflow to act on.
"""
import json
import os
import re
import sys
import urllib.request

API_URL = "https://onedrive.lk233.link/api?path=/wrt_release/lk_h3c_hl202_du_c"
BASELINE_FILE = os.path.join(os.path.dirname(__file__), "..", "firmware-baseline.txt")
VERSION_RE = re.compile(r"^\d{2}\.\d{2}\.\d{2}_\d{2}\.\d{2}\.\d{2}$")


def fetch_latest():
    request = urllib.request.Request(API_URL, headers={"User-Agent": "hl202-firmware-check"})
    with urllib.request.urlopen(request, timeout=30) as response:
        data = json.load(response)
    names = [
        item["name"]
        for item in data.get("folder", {}).get("value", [])
        if VERSION_RE.match(item.get("name", ""))
    ]
    if not names:
        raise RuntimeError("no firmware version folders found in API response")
    return max(names)


def main():
    with open(BASELINE_FILE, encoding="utf-8") as f:
        baseline = f.read().strip()
    latest = fetch_latest()
    has_update = latest > baseline
    print(f"baseline={baseline} latest={latest} has_update={has_update}")
    output = os.environ.get("GITHUB_OUTPUT")
    if output:
        with open(output, "a", encoding="utf-8") as f:
            f.write(f"baseline={baseline}\n")
            f.write(f"latest={latest}\n")
            f.write(f"has_update={'true' if has_update else 'false'}\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
