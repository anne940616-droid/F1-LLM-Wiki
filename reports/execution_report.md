# F1 知識庫與教學簡報專案 — 實際執行紀錄與驗證報告 (Execution Report)

**執行時間：** 2026-11-29  
**專案名稱：** F1 LLM Wiki & Slide Generation (第十週作業實作)  
**簡報主題：** Why F1 Is More Than Speed — F1 輪胎與比賽策略入門  
**簡報檔案：** `slides/index.html` (剛好 12 頁)  

---

## 1. 核心指標與執行成果總覽

| 指標項目 | 規範要求 | 本次實際執行結果 | 達成狀態 |
| :--- | :--- | :--- | :---: |
| **已核實來源數量 (Sources)** | $\ge 5$ 筆具可追溯 URL 來源 | **8 筆** (S01 至 S08 全數通過 HTTPS 格式與範圍查核) | **達成 (160%)** |
| **Wiki 正式入門條目** | 具備對應來源引用之主題 | **5 篇** 正式條目 + 49 篇長期研究 Backlog | **達成** |
| **教學簡報頁數** | 8 – 15 頁 | **剛好 12 頁** (`exact_12_slides: true`) | **達成** |
| **簡報來源覆蓋率** | 100% 具備客觀 Wiki 來源支持 | **100%** (12 頁皆具 `[Sxx]` 標註與 Citation Bar) | **達成** |
| **未查證宣稱數量** | 0 筆 | **0 筆** (無憑空造假之數據或規則) | **達成** |
| **本地靜態 Lint 檢查** | `check_wiki.py` 通過 | **8 / 8 項全數通過 (100%)** | **達成** |
| **瀏覽器實機測試** | 實際執行跨裝置渲染檢驗 | **3 / 3 項全數通過** (桌面、手機、DOM 互動元件) | **達成** |

---

## 2. 來源資料庫清查 (8 筆官方筆記)

| ID | 來源標題 | 發布機構 | 適用賽季 | 查核狀態 | 涵蓋主題 |
| :---: | :--- | :--- | :---: | :---: | :--- |
| **S01** | The beginner’s guide to F1 tyres | Formula 1 (FOM) | 2026 | Verified Official Notes | 2026 輪胎微型化規格、乾地 C1–C5 配方、週末輪胎配額 (13套/12套/摩納哥3套) |
| **S02** | Tyre compounds selected for final 3 races | Pirelli | 2026 | Verified Press Notes | 2026 季末卡達 (C1–C3) vs 拉斯維加斯 (C3–C5) 配方選擇；C3 軟/硬相對性 |
| **S03** | F1 slang explained: A beginner's guide | Formula 1 | General / Terminology | Verified Official Notes | Undercut 機制、Blistering、Graining、Flatspot、Tyre Cliff、Marbles、Dirty Air |
| **S04** | F1 Glossary – language of F1 (U-Z) | Formula 1 | General / 2026 | Verified Glossary U–Z | Undercut 與 Cover Off、VSC 目標時間差與重啟機制、Wheel Gun、2026 縮短軸距 |
| **S05** | F1 Glossary – language of F1 (K-O) | Formula 1 | General / 2026 | Verified Glossary K–O | Overcut 延後進站定義、Overtake Mode、Out-lap、Lock-up、MGU-H 移除與 MGU-K 增強 |
| **S06** | F1 2026 regulation terminology update | FOM | 2026 | Verified Summary | Overtake Mode、Boost Mode、Active Aero 主動空力翼片區隔 |
| **S07** | FIA F1 Championship regulation index | FIA | 2026 | Verified Summary | 2026 Sporting Issue 09 與 Technical Issue 21 目錄版本索引 |
| **S08** | The beginner’s guide to the F1 Sprint | Formula 1 | 2026 | Verified Guide Notes | 2026 年 6 站衝刺賽、100km 賽程、前 8 名積分 (8–1)、22 車淘汰新制、換底盤維修區起跑 |

---

## 3. 簡報逐頁來源引用與覆蓋清冊 (12 頁)

依據 `reports/slide_coverage_report.json` 之自動化稽核結果：

```json
{
  "total_slides": 12,
  "exact_12_slides": true,
  "all_slides_have_citations": true,
  "coverage_rate": 1.0,
  "citations_by_slide": {
    "slide_1": ["S01", "S02", "S03", "S04", "S05", "S06", "S08"],
    "slide_2": ["S01", "S03", "S04", "S05"],
    "slide_3": ["S01", "S08"],
    "slide_4": ["S01", "S02"],
    "slide_5": ["S03", "S05"],
    "slide_6": ["S01", "S04", "S05"],
    "slide_7": ["S03", "S04", "S05"],
    "slide_8": ["S03", "S05"],
    "slide_9": ["S04"],
    "slide_10": ["S03", "S04", "S05", "S08"],
    "slide_11": ["S01", "S04", "S05", "S06", "S07"],
    "slide_12": ["S01", "S02", "S03", "S04", "S05", "S06", "S07", "S08"]
  }
}
```

---

## 4. 靜態 Lint 檢查結果 (`scripts/check_wiki.py`)

執行輸出紀錄（儲存於 `reports/ingest_lint_report.json`）：
- `at_least_five_source_notes`: **True** (目前為 8 筆)
- `source_urls_https`: **True** (全數為 https:// 官方網址)
- `source_has_scope_and_status`: **True** (皆具備適用年份、限制警告與查核狀態)
- `source_files_exist`: **True** (wiki/sources/S01.md 至 S08.md 皆存在)
- `source_index_exists`: **True** (wiki/index.md 存在)
- `topics_have_source_links`: **True** (全部 5 篇主題皆有 `[Sxx]` 引用)
- `agents_md_present`: **True**
- `ingest_log_present`: **True** (wiki/log.md 完整維護)
- **總計：8 項全數通過 (8/8, 100%)**

---

## 5. 瀏覽器實機測試紀錄 (`scripts/test_browser.py`)

本專案拒絕虛構測試數據，透過呼叫本機 Google Chrome (Headless) 針對 `slides/index.html` 進行跨環境渲染測試，詳細結果已記錄於 `reports/browser_test_report.json`：

### (1) 桌面端渲染測試 (Desktop Viewport: 1440 x 900)
- **測試命令：** `Google Chrome --headless=new --window-size=1440,900 --screenshot=/tmp/f1_slide_desktop.png`
- **測試結果：** **PASSED**
- **截圖檔案：** `/tmp/f1_slide_desktop.png` (檔案大小：`129,558 bytes` 約 127 KB)
- **視覺呈現：** 賽車雜誌雙欄排版正常，頂部遙測列、進度條、深色模式漸層與按鈕邊框皆無破版。

### (2) 手機端響應式測試 (Mobile Viewport: 375 x 812, iPhone X 規格)
- **測試命令：** `Google Chrome --headless=new --window-size=375,812 --screenshot=/tmp/f1_slide_mobile.png`
- **測試結果：** **PASSED**
- **截圖檔案：** `/tmp/f1_slide_mobile.png` (檔案大小：`70,884 bytes` 約 69 KB)
- **視覺呈現：** CSS 響應斷點正常觸發，卡片欄位自動堆疊為單欄（Single Column），字型自動等比縮放，橫向無水平捲軸溢出。

### (3) DOM 元件與互動邏輯掛載驗證 (Headless DOM Dump)
- `exact_12_slides_rendered`: **True** (準確抓取 12 個 slide 區塊)
- `initial_active_slide_is_1`: **True** (預設啟動 Slide 1 啟用)
- `canvas_degradation_chart_rendered`: **True** (`<canvas id="degradationChart">` 成功掛載)
- `interactive_tyre_selector_rendered`: **True** (輪胎切換器與配方按鈕成功渲染)
- `interactive_quiz_rendered`: **True** (兩道題目與選項按鈕完全掛載)
- `table_of_contents_modal_present`: **True** (TOC 目錄彈窗結構完整)
- `citation_modal_present`: **True** (來源彈出視窗結構完整)
- `progress_bar_present`: **True**
- `theme_attribute_initialized`: **True** (`data-theme="dark"` 成功載入)
- **綜合狀態：全部通過 (overall_passed: true)**
