"""Build data/*.csv from the twelve ONS series in archive/ (dataset MRET).
    python3 scripts/build.py        (standard library only)

  data/uk-trade-eu-monthly.csv  one row per month from January 1997
  data/uk-trade-eu-annual.csv   one row per calendar year (ONS's annual figures)
Columns: UK goods exports to and imports from the EU and non-EU countries, £ million, seasonally
adjusted, balance of payments basis; in current prices, in chained volume measures (real terms,
2024 prices), and in current prices excluding precious metals. Values copied unchanged.
The build stops if a series title changes, a month is missing, months differ between series, or
the chained volume series stops equalling current prices in its reference year (2024).
"""
import csv, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
REF_YEAR = "2024"
SERIES = {  # column: (CDID, expected title)
    "eu_exports": ("L87S", "Trade in Goods (T): EU: Exports: BOP: CP: SA"),
    "eu_imports": ("L87U", "Trade in Goods (T): EU: Imports: BOP: CP: SA"),
    "non_eu_exports": ("L87M", "Trade in Goods (T): Non-EU: Exports: BOP: CP: SA"),
    "non_eu_imports": ("L87O", "Trade in Goods (T): Non-EU: Imports: BOP: CP: SA"),
    "eu_exports_real": ("LGCN", "Trade in Goods (T): EU: Exports: BOP: CVM: SA"),
    "eu_imports_real": ("LGDF", "Trade in Goods (T): EU: Imports: BOP: CVM: SA"),
    "non_eu_exports_real": ("LGEB", "Trade in Goods (T): Non-EU: Exports: BOP: CVM: SA"),
    "non_eu_imports_real": ("LGEU", "Trade in Goods (T): Non-EU: Imports: BOP: CVM: SA"),
    "eu_exports_ex_precious_metals": ("FSL4", "Total EU less precious metals (inc non monetary gold): EU (EUlessPM): Exports: BOP: CP: SA"),
    "eu_imports_ex_precious_metals": ("FSL5", "Total EU less precious metals (inc non monetary gold): EU (EUlessPM): Imports: BOP: CP: SA"),
    "non_eu_exports_ex_precious_metals": ("FSL7", "Total Non-EU less precious metals (inc non monetary gold): Non-EU (NonEUlessPM): Exports: BOP: CP: SA"),
    "non_eu_imports_ex_precious_metals": ("FSL8", "Total Non-EU less precious metals (inc non monetary gold): Non-EU (NonEUlessPM): Imports: BOP: CP: SA"),
}
MONTHS = ["JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC"]


def fail(msg):
    raise SystemExit(f"build: {msg}")


monthly, annual = {}, {}
for col, (cdid, title) in SERIES.items():
    rows = list(csv.reader(open(ROOT / "archive" / f"{cdid.lower()}.csv", encoding="utf-8")))
    meta = {r[0]: r[1] for r in rows if len(r) == 2}
    if meta.get("Title") != title or meta.get("CDID") != cdid:
        fail(f"{cdid}: title is now {meta.get('Title')!r}")
    for r in rows:
        if len(r) != 2 or not re.fullmatch(r"-?\d+", r[1]):
            continue
        if re.fullmatch(r"\d{4}", r[0]):
            annual.setdefault(r[0], {"year": r[0]})[col] = int(r[1])
        elif m := re.fullmatch(r"(\d{4}) ([A-Z]{3})", r[0]):
            key = f"{m[1]}-{MONTHS.index(m[2]) + 1:02d}-01"
            monthly.setdefault(key, {"month": key})[col] = int(r[1])

cols = list(SERIES)
months = sorted(monthly)
if months[0] != "1997-01-01":
    fail(f"monthly data starts {months[0]}")
expect = [f"{y}-{m:02d}-01" for y in range(1997, 2100) for m in range(1, 13)][:len(months)]
if months != expect:
    fail("months are not consecutive")
for k in months:
    if set(monthly[k]) != {"month", *cols}:
        fail(f"{k}: series missing {set(cols) - set(monthly[k])}")
years = [y for y in sorted(annual) if set(annual[y]) == {"year", *cols}]
for a, b in [("eu_exports", "eu_exports_real"), ("non_eu_imports", "non_eu_imports_real")]:
    if annual[REF_YEAR][a] != annual[REF_YEAR][b]:
        fail(f"chained volume reference year is no longer {REF_YEAR} ({a} {annual[REF_YEAR][a]} vs {annual[REF_YEAR][b]})")


def write(name, rows, key):
    with open(ROOT / "data" / name, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=[key, *cols], lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    print(f"data/{name}: {len(rows)} rows, {rows[0][key]} to {rows[-1][key]}")


write("uk-trade-eu-monthly.csv", [monthly[k] for k in months], "month")
write("uk-trade-eu-annual.csv", [annual[y] for y in years], "year")
