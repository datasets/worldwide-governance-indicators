"""Build the Worldwide Governance Indicators (World Bank) from the Data360 API.

Six indicators (voice and accountability, political stability and absence of violence/terrorism,
government effectiveness, regulatory quality, rule of law, control of corruption), each with the
estimate (about -2.5 to 2.5) and its standard error, the 0-100 score and its 90% bounds, and the number of sources, for every economy and year.
Writes data/wgi.csv (one row per economy, year and indicator) and data/latest.csv (latest year, wide).

Standard library only. Run: python3 scripts/build.py
"""
import csv
import json
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
API = "https://data360api.worldbank.org/data360/data?"
INDICATORS = {"GOV_WGI_VA": "voice_and_accountability", "GOV_WGI_PV": "political_stability", "GOV_WGI_GE": "government_effectiveness",
              "GOV_WGI_RQ": "regulatory_quality", "GOV_WGI_RL": "rule_of_law", "GOV_WGI_CC": "control_of_corruption"}
BREAKDOWNS = {"WGI_EST": "estimate", "WGI_SE": "standard_error", "WGI_SC": "score", "WGI_SC_LB": "score_lower", "WGI_SC_UB": "score_upper", "WGI_SR": "sources"}


def get(params, tries=4):
    url = API + urllib.parse.urlencode(params)
    for i in range(1, tries + 1):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=120) as r:
                return json.loads(r.read())
        except Exception:
            if i == tries:
                raise
            time.sleep(20 * i)


def countries():
    req = urllib.request.Request("https://api.worldbank.org/v2/country?format=json&per_page=400", headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=300) as r:
        names = {c["id"]: c["name"] for c in json.loads(r.read())[1]}
    # Economies WGI covers that the World Bank country list does not.
    names.update({"AIA": "Anguilla", "ANT": "Netherlands Antilles (former)", "COK": "Cook Islands", "GUF": "French Guiana",
                  "JEY": "Jersey, Channel Islands", "MTQ": "Martinique", "NIU": "Niue", "REU": "Reunion", "TWN": "Taiwan, China"})
    return names


def main():
    vals = {}
    for ind in INDICATORS:
        for bd in BREAKDOWNS:
            skip = 0
            while True:
                page = get({"DATABASE_ID": "WB_WGI", "INDICATOR": ind, "COMP_BREAKDOWN_1": bd, "top": 1000, "skip": skip})
                rows = page["value"]
                for x in rows:
                    if x["OBS_VALUE"] not in (None, ""):
                        vals[(x["REF_AREA"], int(x["TIME_PERIOD"]), ind, bd)] = float(x["OBS_VALUE"])
                skip += len(rows)
                if not rows or skip >= page["count"]:
                    break
    names = countries()
    keys = sorted({(a, y, i) for a, y, i, _ in vals})
    if len(keys) < 30000:
        sys.exit(f"only {len(keys)} economy-year-indicator rows")
    out = []
    for a, y, i in keys:
        v = {bd: vals.get((a, y, i, bd)) for bd in BREAKDOWNS}
        f2 = lambda x, nd: "" if x is None else f"{x:.{nd}f}"
        out.append([names.get(a, a), a, y, INDICATORS[i], f2(v["WGI_EST"], 2), f2(v["WGI_SE"], 2), f2(v["WGI_SC"], 1),
                    f2(v["WGI_SC_LB"], 1), f2(v["WGI_SC_UB"], 1), "" if v["WGI_SR"] is None else int(v["WGI_SR"])])
    out.sort(key=lambda r: (r[0], r[2], list(INDICATORS.values()).index(r[3])))
    with open(ROOT / "data" / "wgi.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["economy", "code", "year", "indicator", "estimate", "standard_error", "score", "score_lower", "score_upper", "sources"])
        w.writerows(out)
    last = max(y for _, y, _ in keys)
    with open(ROOT / "data" / "latest.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["economy", "code", "year"] + [f"{v}_score" for v in INDICATORS.values()])
        for a in sorted({k[0] for k in keys}, key=lambda c: names.get(c, c)):
            sc = [vals.get((a, last, i, "WGI_SC")) for i in INDICATORS]
            if all(v is None for v in sc):
                continue
            w.writerow([names.get(a, a), a, last] + ["" if v is None else f"{v:.1f}" for v in sc])
    print(f"{len(out)} rows, {len({k[0] for k in keys})} economies, {min(k[1] for k in keys)}-{last}")


if __name__ == "__main__":
    main()
