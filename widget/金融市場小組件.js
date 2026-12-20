// 每日金融市場 主畫面小組件（Scriptable 用）
// 安裝：App Store 下載 Scriptable → 新增腳本 → 貼上本檔全部內容 → 把下面的 DATA_URL 改成你的網站網址
// 主畫面長按 → 加入小組件 → Scriptable → 選中型 → 編輯小組件 → Script 選這個腳本
const SITE_URL = "https://YOUR-NAME.github.io/market-daily/";
const DATA_URL = SITE_URL + "data.json";

const UP = new Color("#d1242f"), DN = new Color("#1a7f37");
const BG = Color.dynamic(new Color("#ffffff"), new Color("#101418"));
const INK = Color.dynamic(new Color("#101418"), new Color("#eef1f4"));
const MUTE = Color.dynamic(new Color("#5b6570"), new Color("#9aa5b1"));
const HI = new Color("#ffd84a");

async function load() {
  const fm = FileManager.local();
  const cache = fm.joinPath(fm.documentsDirectory(), "market-daily-cache.json");
  try {
    const r = new Request(DATA_URL + "?t=" + Date.now());
    r.timeoutInterval = 15;
    const d = await r.loadJSON();
    fm.writeString(cache, JSON.stringify(d));
    return d;
  } catch (e) {
    if (fm.fileExists(cache)) return JSON.parse(fm.readString(cache));
    throw e;
  }
}

function fmt(n, dp) {
  if (n == null || isNaN(n)) return "—";
  return Number(n).toLocaleString("en-US", { minimumFractionDigits: dp, maximumFractionDigits: dp });
}

function row(stack, label, value, chg, small) {
  const r = stack.addStack();
  r.centerAlignContent();
  const l = r.addText(label);
  l.font = Font.mediumSystemFont(small ? 11 : 12);
  l.textColor = MUTE;
  l.lineLimit = 1;
  r.addSpacer();
  const v = r.addText(value);
  v.font = Font.boldSystemFont(small ? 12 : 13);
  v.textColor = INK;
  if (chg != null && !small) {
    r.addSpacer(6);
    const c = r.addText((chg >= 0 ? "▲" : "▼") + Math.abs(chg).toFixed(2) + "%");
    c.font = Font.semiboldSystemFont(12);
    c.textColor = chg >= 0 ? UP : DN;
  } else if (chg != null) {
    v.textColor = chg >= 0 ? UP : DN;
  }
}

async function build() {
  const w = new ListWidget();
  w.backgroundColor = BG;
  w.url = SITE_URL;
  w.setPadding(12, 14, 12, 14);
  w.refreshAfterDate = new Date(Date.now() + 30 * 60 * 1000);
  const fam = config.widgetFamily || "medium";
  let d;
  try { d = await load(); } catch (e) {
    const t = w.addText("無法載入資料，請檢查網址");
    t.textColor = INK; t.font = Font.systemFont(12);
    return w;
  }
  const I = n => d.indices.find(x => x.name === n) || {};
  const head = w.addStack();
  head.centerAlignContent();
  const tag = head.addStack();
  tag.backgroundColor = HI; tag.cornerRadius = 4; tag.setPadding(1, 5, 1, 5);
  const tt = tag.addText("金融市場"); tt.font = Font.boldSystemFont(11); tt.textColor = new Color("#101418");
  head.addSpacer();
  const upd = head.addText((d.pricesUpdated || d.updated || "").replace("（台北時間）", "").slice(5));
  upd.font = Font.systemFont(10); upd.textColor = MUTE;
  w.addSpacer(6);

  const small = fam === "small";
  const items = [
    ["台股", I("加權指數").value, I("加權指數").chg, 0],
    ["S&P 500", I("S&P 500").value, I("S&P 500").chg, 0],
    ["日經", I("日經 225").value, I("日經 225").chg, 0],
    ["黃金", d.commodities[0]?.value, d.commodities[0]?.chg, 0],
    ["布蘭特", d.commodities[1]?.value, d.commodities[1]?.chg, 2],
    ["美元/台幣", d.fx[0]?.value, d.fx[0]?.chg, 3],
  ];
  const list = small ? items.slice(0, 4) : items;
  if (fam === "large") {
    for (const it of list) { row(w, it[0], fmt(it[1], it[3]), it[2], false); w.addSpacer(4); }
    w.addSpacer(8);
    const h = w.addText("最新新聞"); h.font = Font.boldSystemFont(13); h.textColor = INK;
    for (const n of (d.news || []).slice(0, 4)) {
      w.addSpacer(4);
      const t = w.addText("・" + n.title); t.font = Font.systemFont(12); t.textColor = INK; t.lineLimit = 2;
    }
  } else {
    for (const it of list) { row(w, it[0], fmt(it[1], it[3]), it[2], small); w.addSpacer(small ? 3 : 2); }
  }
  w.addSpacer();
  return w;
}

const widget = await build();
if (config.runsInWidget) Script.setWidget(widget);
else await widget.presentMedium();
Script.complete();
