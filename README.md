# 每日金融市場

一個繁體中文的金融市場儀表板網站，整理台股、美股、日股、韓股、歐股、中港股的大盤與產業龍頭股價，加上各國 CPI、黃金原油、匯率、央行利率、各國政策、財經新聞與技術分析。網站放在 GitHub Pages，股價與新聞由 GitHub Actions 每小時自動更新，也能加到手機主畫面，並提供 iPhone 主畫面小組件。

> 本網站內容僅供資訊參考，不構成任何投資建議或買賣邀約。市場有風險，投資前請自行判斷並諮詢專業顧問。

---

## 目錄

1. [功能](#功能)
2. [資料來源與更新頻率](#資料來源與更新頻率)
3. [架設步驟](#架設步驟)
4. [加到手機主畫面](#加到手機主畫面)
5. [iPhone 主畫面小組件](#iphone-主畫面小組件)
6. [自訂](#自訂)
7. [檔案結構](#檔案結構)
8. [data.json 欄位說明](#datajson-欄位說明)
9. [常見問題](#常見問題)
10. [限制](#限制)

---

## 功能

網站分成七個分頁，右上角可以切換亮色或暗色模式（會記住你的選擇）。顏色依台灣習慣：**紅色為漲、綠色為跌**。

| 分頁 | 內容 |
|---|---|
| 總覽 | 今日重點、六個關鍵數字（台股、S&P 500、日經、黃金、布蘭特原油、美元兌台幣）、各國股市漲跌長條圖、5 則頭條 |
| 大盤 | 台灣、美國、日本、韓國、中國、香港、歐洲共 14 個指數，依地區分組 |
| 產業前十 | 台股、美股、日股、韓股、歐股、中國／香港六個市場，每個市場 5 個產業、每個產業 10 家公司，共 300 檔。每檔顯示股價、漲跌幅、基本面、獲利與財報重點、量能分析 |
| 物價與匯率 | 六國 CPI 年增率、黃金、原油、美國 10 年公債殖利率、5 種主要匯率、各國央行政策利率 |
| 各國政策 | 台灣、美國、日本、韓國、歐洲、中國的貨幣、財政與產業政策，可依國家篩選 |
| 財經新聞 | 10 個新聞網站的最新新聞，可依台灣、美國、國際分類篩選，每則附原文連結 |
| 技術分析 | 台股、S&P 500、黃金、原油、歐元的趨勢、支撐與壓力，市場走向判斷與下週行事曆 |

### 量能分析怎麼算

- **量比**：今日成交量 ÷ 近 20 個交易日平均成交量。1.5 倍以上標示「明顯放量」，0.7 倍以下標示「量縮」。
- **52 週位置**：（現價 − 52 週低點）÷（52 週高點 − 52 週低點）。0% 代表在一年最低點，100% 代表在一年最高點。
- **近一週漲跌**：與 5 個交易日前收盤價相比。

---

## 資料來源與更新頻率

| 資料 | 來源 | 更新 |
|---|---|---|
| 個股股價、指數、黃金、原油、殖利率、匯率 | Yahoo 財經（`tools/quotes.py`） | 每天台北時間 07:05–21:05 每小時 |
| 財經新聞 | 各大新聞網站 RSS（`tools/news.py`） | 同上 |
| 基本面與財報重點、各國政策、CPI、央行利率、技術分析 | 建立網站時整理（2026/12/20 版本） | 不會自動更新，可手動編輯 `data.json` |

新聞來源（可在 `tools/feeds.json` 增減）：

| 分類 | 網站 |
|---|---|
| 台灣 | 中央社財經、自由財經、Google 新聞財經 |
| 美國 | CNN Business、CNBC、MarketWatch、Yahoo Finance、紐約時報商業 |
| 國際 | BBC Business、日經亞洲 |

新聞保留 3 天內最新的 60 則。某個網站一時抓不到時會自動略過；全部都抓不到時保留上一次的新聞。

> 交易時段的股價約延遲 15–20 分鐘，並且每小時才更新一次，不是逐筆即時報價。美股在台灣晚上交易，21:05 之後到隔天 07:05 之間不會更新。

---

## 架設步驟

### 1. 建立儲存庫

到 [github.com/new](https://github.com/new)：

| 欄位 | 建議設定 |
|---|---|
| Repository name | `market-daily` |
| Description | 每日金融市場：台美日韓歐中股市、匯率、原物料與財經新聞，每小時自動更新的繁體中文儀表板 |
| Public / Private | **Public**（免費帳號只有公開儲存庫能用 GitHub Pages） |
| Add README | 不要勾（本專案已附 README） |
| Add .gitignore | No .gitignore（本專案已附） |
| Add license | MIT License（可選） |
| Hash algorithm | 維持預設的 SHA-1 |

### 2. 上傳檔案

1. 在新儲存庫頁面點「uploading an existing file」。
2. 把壓縮檔解開後的**所有檔案和資料夾**拖進去，包括 `.github` 和 `.gitignore` 這兩個隱藏項目。Windows 要先在檔案總管的「檢視」開啟「顯示隱藏的項目」。
3. 按「Commit changes」。

### 3. 開啟 GitHub Pages

1. 到儲存庫的「Settings」→「Pages」。
2. Source 選「Deploy from a branch」。
3. Branch 選 `main`，資料夾選 `/ (root)`，按「Save」。
4. 大約一分鐘後，網站會出現在 `https://你的帳號.github.io/market-daily/`。

### 4. 開啟自動更新

1. 到「Actions」分頁，如果看到提示，按「I understand my workflows, go ahead and enable them」。
2. 左側點「更新股價與新聞」，右側按「Run workflow」先手動跑一次。
3. 綠色勾勾代表成功，`data.json` 會多一筆「更新股價與新聞」的提交。之後每小時會自動執行。

> GitHub 在儲存庫 60 天沒有任何活動時會暫停排程。因為這個流程每小時都會提交 `data.json`，正常情況下不會被暫停。

---

## 加到手機主畫面

**iPhone**：用 Safari 打開網站 → 按下方的分享按鈕 → 選「加入主畫面」→ 按「新增」。

**Android**：用 Chrome 打開網站 → 右上角選單 → 「加到主畫面」或「安裝應用程式」。

主畫面會出現黃色圖示，點開就是全螢幕的網站，看起來像一個 App。

---

## iPhone 主畫面小組件

iPhone 的小組件只能由 App 提供，所以這裡使用免費的 **Scriptable** App 來顯示。

1. 從 App Store 下載 **Scriptable**。
2. 打開 Scriptable，按右上角「＋」新增腳本。
3. 把 `widget/金融市場小組件.js` 的全部內容貼上。
4. 把最上面這一行改成你的網站網址（結尾要有 `/`）：
   ```js
   const SITE_URL = "https://你的帳號.github.io/market-daily/";
   ```
5. 按左上角「Done」儲存，可以先按右下角 ▶ 預覽。
6. 回到主畫面，長按空白處 → 左上角「＋」→ 搜尋 Scriptable → 選中型或大型 → 「加入小組件」。
7. 長按剛加入的小組件 → 「編輯小組件」→ Script 選剛剛的腳本。

| 尺寸 | 顯示內容 |
|---|---|
| 小型 | 台股、S&P 500、日經、黃金 |
| 中型 | 再加上布蘭特原油、美元兌台幣，以及漲跌幅 |
| 大型 | 中型的全部內容，加上最新 4 則新聞標題 |

點一下小組件會打開網站。小組件多久刷新由 iOS 決定，通常是 15–60 分鐘。沒有網路時會顯示上一次的資料。

---

## 自訂

### 增減新聞來源

編輯 `tools/feeds.json`，每一行是一個新聞來源：

```json
{"name": "顯示名稱", "group": "台灣", "url": "https://example.com/rss.xml"}
```

`group` 只能填 `台灣`、`美國`、`國際`、`原物料與匯市` 其中之一。網址必須是 RSS 或 Atom 格式。

### 增減股票

編輯 `data.json` 的 `stocks`。每檔股票是一個陣列：

```json
["公司名稱", "代號", "基本面", "獲利與財報", "籌碼備註", "Yahoo 代碼"]
```

Yahoo 代碼的格式：

| 市場 | 範例 |
|---|---|
| 台股上市／上櫃 | `2330.TW`、`6488.TWO`（上市找不到時會自動改用上櫃） |
| 美股 | `AAPL`、`BRK-B` |
| 日股 | `7203.T` |
| 韓股 | `005930.KS`（KOSDAQ 用 `.KQ`） |
| 上海／深圳 | `600519.SS`、`000858.SZ` |
| 香港 | `0700.HK` |
| 歐洲 | `ASML.AS`、`SAP.DE`、`MC.PA`、`SHEL.L`、`NESN.SW` |

### 改變更新時間

編輯 `.github/workflows/update-quotes.yml` 裡的 `cron`。時間是 UTC，台北時間減 8 小時。例如每 30 分鐘一次：`"5,35 23,0-13 * * *"`。

---

## 檔案結構

```
market-daily/
├── index.html                    網站頁面（所有內容從 data.json 讀取）
├── data.json                     行情、新聞、政策、分析資料
├── manifest.webmanifest          加到主畫面時的名稱、顏色與圖示
├── icon-192.png                  App 圖示
├── icon-512.png                  App 圖示（大）
├── apple-touch-icon.png          iPhone 主畫面圖示
├── tools/
│   ├── quotes.py                 從 Yahoo 財經抓報價
│   ├── news.py                   抓新聞網站 RSS
│   └── feeds.json                新聞來源清單
├── widget/
│   └── 金融市場小組件.js          Scriptable 小組件腳本
├── .github/workflows/
│   └── update-quotes.yml         每小時自動更新股價與新聞
├── .gitignore
└── README.md
```

---

## data.json 欄位說明

| 欄位 | 內容 |
|---|---|
| `headline`、`summary` | 總覽頁的標題與摘要 |
| `asOfLabel`、`updated` | 資料基準日與最後整理時間 |
| `pricesUpdated`、`newsUpdated` | 股價與新聞最後自動更新時間 |
| `indices` | 大盤指數：`name`、`region`、`value`、`chg`（%）、`sym`（Yahoo 代碼） |
| `commodities` | 黃金、原油、殖利率：`value`、`chg`、`week`（近一週 %） |
| `fx` | 匯率：`pair`、`value`、`chg` |
| `cpi` | 各國 CPI：`country`、`value`、`month`、`note` |
| `rates` | 央行利率：`bank`、`rate`、`move` |
| `stocks` | 六個市場的產業前十（見上方格式） |
| `quotes` | 每個 Yahoo 代碼的最新報價：`p` 價格、`c` 漲跌 %、`w` 近一週 %、`v` 成交量、`av` 20 日均量、`hi`/`lo` 52 週高低、`cur` 幣別 |
| `policy` | 各國政策：`country`、`title`、`body`、`src` |
| `news` | 新聞：`time`、`tag`（來源）、`group`、`title`、`body`、`src` |
| `technical`、`outlook` | 技術分析、市場走向與行事曆 |

---

## 常見問題

**網站打開是空白或顯示「資料載入失敗」？**
確認 `data.json` 有上傳到儲存庫根目錄，而且 GitHub Pages 已開啟。直接用電腦開 `index.html` 檔案會因瀏覽器限制讀不到 `data.json`，要透過網址開啟。

**Actions 顯示紅色叉叉？**
點進去看哪一步失敗。「抓取 Yahoo 財經報價」失敗通常是 Yahoo 暫時擋住，下一小時會再試。「提交 data.json」失敗時，到「Settings」→「Actions」→「General」→「Workflow permissions」選「Read and write permissions」。

**某個新聞網站一直沒有新聞？**
在 Actions 的執行紀錄裡找 `skip 網站名稱`，代表那個網站的 RSS 抓不到或網址已失效，可以從 `tools/feeds.json` 刪掉或換網址。

**小組件顯示「無法載入資料」？**
檢查腳本裡的 `SITE_URL` 是否正確、結尾有沒有 `/`，並確認在 Safari 能打開 `你的網址/data.json`。

---

## 限制

- 股價約延遲 15–20 分鐘，每小時更新一次，不是逐筆即時報價。
- Yahoo 財經的報價介面沒有正式公開，格式可能改變，屆時需要調整 `tools/quotes.py`。
- 英文新聞維持原文，不會翻譯。
- 基本面、政策、CPI、技術分析不會自動更新。
- 本網站內容僅供參考，不構成投資建議。
