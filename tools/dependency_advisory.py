"""Explicit, networked qualification check of public PyPI dependency pins.

Normal validation never imports or invokes main(). No credentials, repository
contents, package downloads, or install actions are sent to advisory services.
"""
import datetime
import json
from pathlib import Path
import re
import sys
from urllib.error import URLError
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
PIN = re.compile(r"([A-Za-z0-9][A-Za-z0-9_.-]{0,127})==([0-9]+(?:\.[0-9]+){1,5})")
ADVISORY = re.compile(r"[A-Za-z0-9][A-Za-z0-9_.:-]{0,127}")
MAX_BYTES = 8 * 1024 * 1024


def normalize(name):
    return re.sub(r"[-_.]+", "-", name).lower()


def read_pins(text):
    pins = []
    seen = set()
    for line in text.splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        match = PIN.fullmatch(line)
        if not match:
            raise ValueError("unsupported pin")
        name, version = match.groups()
        name = normalize(name)
        if name in seen or len(pins) >= 128:
            raise ValueError("duplicate or excessive pins")
        seen.add(name)
        pins.append((name, version))
    if not pins:
        raise ValueError("empty lock")
    return pins


def fetch_json(url, payload=None):
    data = None if payload is None else json.dumps(payload).encode("utf-8")
    request = Request(url, data=data, headers={
        "Accept": "application/json", "Content-Type": "application/json",
        "User-Agent": "uas-dependency-qualification/0.1"})
    with urlopen(request, timeout=12) as response:
        if response.geturl() != url or response.status != 200:
            raise ValueError("unexpected response")
        raw = response.read(MAX_BYTES + 1)
    if len(raw) > MAX_BYTES:
        raise ValueError("response too large")
    return json.loads(raw)


def advisory_ids(rows):
    if not isinstance(rows, list):
        raise ValueError("invalid advisories")
    ids = []
    for row in rows:
        key = row.get("id") if isinstance(row, dict) else None
        if not isinstance(key, str) or not ADVISORY.fullmatch(key):
            raise ValueError("invalid advisory ID")
        ids.append(key)
    return sorted(set(ids))


def pypi_result(data, name, version):
    if not isinstance(data, dict) or not isinstance(data.get("info"), dict):
        raise ValueError("invalid release response")
    info = data["info"]
    if (not isinstance(info.get("name"), str) or normalize(info["name"]) != name
            or info.get("version") != version or type(info.get("yanked")) is not bool):
        raise ValueError("release identity unavailable")
    return {"ids": advisory_ids(data.get("vulnerabilities")),
            "yanked": info["yanked"]}


def osv_results(data, count):
    if not isinstance(data, dict) or not isinstance(data.get("results"), list):
        raise ValueError("invalid OSV response")
    rows = data["results"]
    if len(rows) != count:
        raise ValueError("OSV count mismatch")
    result = []
    for row in rows:
        if (not isinstance(row, dict) or set(row) - {"vulns", "next_page_token"}
                or row.get("next_page_token")):
            raise ValueError("incomplete OSV result")
        result.append(advisory_ids(row.get("vulns", [])))
    return result


def main():
    pins = read_pins((ROOT / "requirements.lock").read_text(encoding="utf-8"))
    rows = [{"package": n, "version": v, "pypi": None, "osv": None}
            for n, v in pins]
    failures = (OSError, URLError, ValueError, UnicodeError, TypeError)
    for row in rows:
        n, v = row["package"], row["version"]
        try:
            data = fetch_json(f"https://pypi.org/pypi/{n}/{v}/json")
            row["pypi"] = pypi_result(data, n, v)
        except failures:
            row["pypi"] = None
    try:
        payload = {"queries": [{"package": {"name": n, "ecosystem": "PyPI"},
                                "version": v} for n, v in pins]}
        results = osv_results(fetch_json("https://api.osv.dev/v1/querybatch", payload),
                              len(pins))
        for row, ids in zip(rows, results):
            row["osv"] = ids
    except failures:
        pass
    incomplete = sum(r["pypi"] is None or r["osv"] is None for r in rows)
    flagged = sum(bool((r["pypi"] or {}).get("ids") or
                       (r["pypi"] or {}).get("yanked") or r["osv"]) for r in rows)
    for row in rows:
        print("ADVISORY_ROW " + json.dumps(row, sort_keys=True))
    summary = {"checked_at": datetime.datetime.now(datetime.timezone.utc).isoformat(),
               "pins": len(rows), "incomplete": incomplete, "flagged": flagged,
               "status": "INCOMPLETE" if incomplete else ("FLAGGED" if flagged else "NO LISTED ADVISORIES")}
    print("ADVISORY_SUMMARY " + json.dumps(summary, sort_keys=True))
    return 2 if incomplete else int(bool(flagged))


if __name__ == "__main__":
    sys.exit(main())
