"""Refresh prices in data.json from Yahoo Finance chart API.
Usage: python3 -I quotes.py /mnt/project-files/market-site/data.json
Updates: d['quotes'][symbol], indices/commodities/fx values that carry a 'sym', d['pricesUpdated'].
"""
import json, sys, time, urllib.request, datetime
from concurrent.futures import ThreadPoolExecutor
P = sys.argv[1]
UA = {"User-Agent": "Mozilla/5.0"}
def chart(sym):
    for host in ("query1", "query2"):
        try:
            u = f"https://{host}.finance.yahoo.com/v8/finance/chart/{urllib.request.quote(sym)}?range=1mo&interval=1d"
            r = json.load(urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=20))
            res = r["chart"]["result"][0]
            m = res["meta"]
            if m.get("regularMarketPrice") is None: return None
            q = res["indicators"]["quote"][0]
            vols = [v for v in (q.get("volume") or []) if v]
            closes = [c for c in (q.get("close") or []) if c is not None]
            prev = m.get("chartPreviousClose")
            # previous session close for daily change
            pc = closes[-2] if len(closes) >= 2 else prev
            price = m["regularMarketPrice"]
            chg = m.get("regularMarketChangePercent")
            if chg is None and pc: chg = (price / pc - 1) * 100
            wk = (price / closes[-6] - 1) * 100 if len(closes) >= 6 else None
            av = sum(vols[-21:-1]) / len(vols[-21:-1]) if len(vols) > 2 else None
            return {"p": price, "c": round(chg, 2) if chg is not None else None, "w": round(wk, 2) if wk is not None else None,
                    "v": m.get("regularMarketVolume"), "av": round(av) if av else None,
                    "hi": m.get("fiftyTwoWeekHigh"), "lo": m.get("fiftyTwoWeekLow"),
                    "cur": m.get("currency"), "t": m.get("regularMarketTime")}
        except Exception:
            time.sleep(0.5)
    return None
d = json.load(open(P))
syms = set()
for mk, secs in d["stocks"].items():
    for s in secs:
        for r in s["items"]:
            if len(r) > 5 and r[5]: syms.add(r[5])
for k in ("indices", "commodities", "fx"):
    for x in d[k]:
        if x.get("sym"): syms.add(x["sym"])
syms = sorted(syms)
with ThreadPoolExecutor(8) as ex:
    res = dict(zip(syms, ex.map(chart, syms)))
# Taiwan OTC fallback
for s in [s for s in syms if s.endswith(".TW") and not res[s]]:
    alt = chart(s[:-3] + ".TWO")
    if alt:
        res[s] = alt
quotes = d.get("quotes", {})
ok = 0
for s, q in res.items():
    if q: quotes[s] = q; ok += 1
d["quotes"] = quotes
for x in d["indices"]:
    q = res.get(x.get("sym"))
    if q: x["value"] = round(q["p"], 2); x["chg"] = q["c"] if q["c"] is not None else x["chg"]
for x in d["commodities"]:
    q = res.get(x.get("sym"))
    if q:
        x["value"] = round(q["p"], 2); x["chg"] = q["c"]; x["week"] = q["w"]
for x in d["fx"]:
    q = res.get(x.get("sym"))
    if q: x["value"] = round(q["p"], 4 if q["p"] < 10 else 3); x["chg"] = q["c"]
tw = datetime.datetime.now(datetime.timezone.utc).replace(tzinfo=None) + datetime.timedelta(hours=8)
d["pricesUpdated"] = tw.strftime("%Y-%m-%d %H:%M") + "（台北時間）"
json.dump(d, open(P, "w"), ensure_ascii=False, indent=2)
print(f"quotes ok {ok}/{len(syms)}; missing:", [s for s in syms if not res[s]])
