"""Download twelve ONS trade-in-goods time series (dataset MRET) into archive/.
    python3 scripts/fetch.py        (standard library only)

UK trade in goods with the EU and with non-EU countries, exports and imports, seasonally adjusted,
balance of payments basis: in current prices (CP), in chained volume measures (CVM, i.e. after
inflation) and in current prices excluding precious metals. One CSV per series from the ONS
time-series generator (annual, quarterly and monthly rows). ONS throttles fast repeat requests,
so calls are spaced 5 seconds apart. Writes archive/<cdid>.csv and archive/sources.json.
Requests carry an identified User-Agent with a project contact; no personal details.
"""
import datetime, hashlib, json, pathlib, time, urllib.request

ARCHIVE = pathlib.Path(__file__).resolve().parent.parent / "archive"
UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
URL = "https://www.ons.gov.uk/generator?format=csv&uri=/economy/nationalaccounts/balanceofpayments/timeseries/{}/mret"
SERIES = ["L87S", "L87U", "L87M", "L87O", "LGCN", "LGDF", "LGEB", "LGEU", "FSL4", "FSL5", "FSL7", "FSL8"]


def get(url):
    for attempt in range(1, 6):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=60) as r:
                return r.read()
        except Exception as e:  # noqa: BLE001 - retry network errors, then fail loudly
            if attempt == 5:
                raise SystemExit(f"fetch: {url}: {e}")
            time.sleep(30 * attempt)


files = []
for cdid in SERIES:
    url = URL.format(cdid.lower())
    body = get(url)
    if not body.startswith(b'"Title"') or f'"CDID","{cdid}"'.encode() not in body:
        raise SystemExit(f"fetch: {url} is not the ONS series CSV for {cdid}")
    (ARCHIVE / f"{cdid.lower()}.csv").write_bytes(body)
    files.append({"name": f"{cdid.lower()}.csv", "url": url, "bytes": len(body), "sha256": hashlib.sha256(body).hexdigest()})
    time.sleep(5)
meta = {"retrieved": datetime.date.today().isoformat(), "userAgent": UA, "files": files}
(ARCHIVE / "sources.json").write_text(json.dumps(meta, indent=2) + "\n")
print(f"{len(files)} series")
