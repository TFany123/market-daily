"""Fetch financial news RSS/Atom feeds listed in tools/feeds.json and write them to data.json["news"].
Usage: python3 -I tools/news.py data.json tools/feeds.json
Keeps up to PER_FEED newest items per source and MAX_TOTAL overall, newest first.
If every feed fails, the existing news list is kept unchanged.
"""
import json, re, sys, html, urllib.request, datetime, email.utils
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor

DATA, FEEDS = sys.argv[1], sys.argv[2]
PER_FEED, MAX_TOTAL, MAX_AGE_H = 8, 60, 72
TPE = datetime.timezone(datetime.timedelta(hours=8))
UA = {"User-Agent": "Mozilla/5.0 (compatible; market-daily/1.0)"}

def text(el, *names):
    for n in names:
        x = el.find(n)
        if x is not None:
            if x.text and x.text.strip():
                return x.text.strip()
            if x.get("href"):
                return x.get("href")
    return ""

def parse_date(s):
    if not s:
        return None
    try:
        return email.utils.parsedate_to_datetime(s)
    except Exception:
        pass
    try:
        return datetime.datetime.fromisoformat(s.replace("Z", "+00:00"))
    except Exception:
        return None

def clean(s, n=160):
    s = html.unescape(re.sub(r"<[^>]+>", " ", s or ""))
    s = re.sub(r"\s+", " ", s).strip()
    return s if len(s) <= n else s[: n - 1] + "…"

ATOM = "{http://www.w3.org/2005/Atom}"

def fetch(feed):
    try:
        req = urllib.request.Request(feed["url"], headers=UA)
        root = ET.fromstring(urllib.request.urlopen(req, timeout=20).read())
    except Exception as e:
        print(f"skip {feed['name']}: {type(e).__name__}")
        return []
    items = root.findall(".//item") or root.findall(f".//{ATOM}entry")
    out = []
    for it in items:
        title = clean(text(it, "title", f"{ATOM}title"), 200)
        link = text(it, "link", f"{ATOM}link")
        if not title or not link.startswith(("https://", "http://")):
            continue
        if link.startswith("http://"):
            link = "https://" + link[7:]
        when = parse_date(text(it, "pubDate", f"{ATOM}updated", f"{ATOM}published", "{http://purl.org/dc/elements/1.1/}date"))
        body = clean(text(it, "description", f"{ATOM}summary", f"{ATOM}content"))
        if body == title or body.startswith(title):
            body = ""
        # Google News titles end with " - 來源"
        source = feed["name"]
        if "news.google.com" in feed["url"] and " - " in title:
            title, pub = title.rsplit(" - ", 1)
            source = pub.strip() or source
            body = ""
        out.append({"when": when, "tag": source, "group": feed["group"], "title": title, "body": body, "src": link})
        if len(out) >= PER_FEED:
            break
    print(f"ok {feed['name']}: {len(out)}")
    return out

feeds = json.load(open(FEEDS))
with ThreadPoolExecutor(6) as ex:
    results = [x for r in ex.map(fetch, feeds) for x in r]

d = json.load(open(DATA))
now = datetime.datetime.now(TPE)
if results:
    seen, items = set(), []
    for x in results:
        key = re.sub(r"\W", "", x["title"].lower())[:60]
        if key in seen or x["src"] in seen:
            continue
        seen.add(key); seen.add(x["src"])
        w = x.pop("when")
        if w is not None:
            if w.tzinfo is None:
                w = w.replace(tzinfo=datetime.timezone.utc)
            w = w.astimezone(TPE)
            if (now - w).total_seconds() > MAX_AGE_H * 3600:
                continue
        x["_t"] = w.timestamp() if w else 0
        x["time"] = w.strftime("%m/%d %H:%M") if w else now.strftime("%m/%d")
        items.append(x)
    items.sort(key=lambda x: x["_t"], reverse=True)
    for x in items:
        x.pop("_t")
    if items:
        d["news"] = items[:MAX_TOTAL]
d["newsUpdated"] = now.strftime("%Y-%m-%d %H:%M") + "（台北時間）"
json.dump(d, open(DATA, "w"), ensure_ascii=False, indent=2)
print(f"news total {len(d['news'])}")
