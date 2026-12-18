# Fact sheet (for the fact check; excluded from DataHub sync)

```sh
python3 - <<'PY'
import csv
a={r['year']:r for r in csv.DictReader(open('data/uk-trade-eu-annual.csv'))}
f=lambda y,k:int(a[y][k])
for k in ('eu_exports_real','eu_imports_real','non_eu_exports_real','non_eu_imports_real'):
    print(k, f('2019',k), f('2025',k), round(100*(f('2025',k)/f('2019',k)-1),1))
print('years with real EU exports <= 2025:', [y for y in a if f(y,'eu_exports_real')<=f('2025','eu_exports_real')])
print('EU balance', [(y, f(y,'eu_exports')-f(y,'eu_imports')) for y in ('2019','2025')])
print('2024 CP = CVM:', f('2024','eu_exports'), f('2024','eu_exports_real'))
PY
```

Expected: real EU exports 211,868 (2019) -> 182,634 (2025), -13.8%; real EU imports 321,241 -> 318,038, -1.0%; real non-EU exports 233,994 -> 208,165, -11.0%; real non-EU imports +8.45% ("8%"). Years at or below 2025: 1997, 1998, 1999, 2009, 2024, 2025. EU goods balance -95,020 (2019), -138,880 (2025). Reference year: 2024 current-price and CVM annual values are equal (182,558).
