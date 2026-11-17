# S01 — The beginner’s guide to F1 tyres (研究筆記與查核紀錄)

> **版權與屬性聲明：** 本文依據專案《AGENTS.md》版權規範，為針對 Formula 1 官方入門指南之研究筆記、結構摘錄與查核紀錄，非未經授權之新聞全文轉載。

- **原始網址：** https://www.formula1.com/en/latest/article/the-beginners-guide-to-formula-1-tyres.61SvF0Kfg29UR2SPhakDqd
- **發布機構：** Formula 1 (Formula One World Championship Limited / FOM)
- **原始發布時間 (datePublished)：** 2023-04-09T11:21:11.343Z
- **最後修訂時間 (dateModified)：** 2025-12-19T00:00:00.000Z
- **適用賽季：** 2026
- **查核確認日：** 2026-11-17
- **連線與取得狀態：** HTTP 200 正常存取；JSON-LD 詮釋資料與頁面章節核實完成。
- **全文狀態：** `content_is_fulltext: false`（依版權規範保留官方出處、結構摘錄、關鍵技術數據與自述研究筆記）

---

## 官方頁面結構與各章節內容摘錄

### 1. Who supplies F1 teams with tyres to go racing?
- 自 2011 年起，義大利輪胎製造商 Pirelli（倍耐力）重返 F1 並擔任單一輪胎供應商。
- Pirelli 目前為 F1 獨家輪胎供應商（sole, exclusive supplier），現行合約效期至 **2027 賽季結束**。

### 2. What tyres are used in F1? (2026 規格變更)
- 配合 2026 年全新技術規則，輪胎尺寸相較 2025 年進行縮小化調整（smaller to suit the new cars）：
  - **輪圈直徑 (Wheel rim diameter)：** 維持 **18 吋 (18 inches)**。
  - **胎面寬度 (Tread width)：** 前輪減少 **25mm**，後輪減少 **30mm**。
  - **輪胎總直徑 (Total diameter)：** 前輪減少 **15mm**，後輪減少 **10mm**。
- **環境永續指標：** 配合 F1 2030 淨零碳排（Net Zero Carbon by 2030）目標，Pirelli 成為首家為賽車運動生產全系列獲得 FSC（Forest Stewardship Council，森林管理委員會）認證輪胎的製造商，F1 亦為首個全面採用 FSC 認證輪胎的賽車錦標賽。

### 3. What about the tyre compounds used at each track?
- **乾地配方範圍：** 2026 賽季提供 **C1、C2、C3、C4、C5** 共 5 種乾地光頭胎配方（slick compounds），由最硬（C1）至最軟（C5）。目前不包含 C6。
- **每站配置：** Pirelli 根據各站賽道特性與氣候，自 C1–C5 中挑選 3 款配方：
  - 當週號數最高者標示為 **紅色（Soft，軟胎）**。
  - 當週號數居中者標示為 **黃色（Medium，中性胎）**。
  - 當週號數最低者標示為 **白色（Hard，硬胎）**。
- **濕地配方：** 另有 **綠色半雨胎（Intermediate）** 與 **藍色全雨胎（Full Wet）**。
- **性能特性：** Soft 提供最高抓地力但衰退快，適合排位賽衝刺；Hard 耐用度高但抓地力較低；Medium 與 Hard 為正賽主要策略配方。

### 4. How many tyres do drivers get each weekend? (輪胎配額)
- **標準大獎賽週末 (Standard GP Weekend)：**
  - 乾地胎：每位車手 **13 套**。
  - 半雨胎：**5 套**。
  - 全雨胎：**2 套**。
  - **Q3 額外配額：** 晉級排位賽 Q3 者，保留額外 1 套 Soft 胎。
  - **正賽使用義務：** 在乾地比賽中，每位車手必須使用至少兩種不同乾地配方。
  - **摩納哥特例 (Monaco Exception)：** 摩納哥站除常規配額外，全雨胎額外提供 1 套（共 3 套全雨胎）。
- **Sprint 週末配額 (Sprint Events Allocation)：**
  - 乾地胎總數降為 **12 套**，具體配置為：**2 套 Hard、4 套 Medium、6 套 Soft**。
  - 雨胎總數增為 **8 套**（具體為 **6 套 Intermediate、2 套 Full Wet**）。

---

## 查核重點與客觀證據
1. 輪胎尺寸規格縮減（-25mm 前寬、-30mm 後寬、-15mm 前徑、-10mm 後徑）確實載於 2026 最新官方入門指南。
2. 乾地配方維持 C1–C5 五款，未列入先前傳聞之 C6。
3. Sprint 週末乾地胎 12 套且明確鎖定 2H/4M/6S 配額；摩納哥站額外多 1 套 Full Wet。

## 使用限制與範圍警告 (Scope Warning)
- 本文為 F1 官方之入門教育性說明文件，不具備法規強制力。
- 輪胎歸還時間點（各節 Practice 結束後的輪胎歸還要求）、正賽強制進站周邊技術程序、胎壓最低限制（Starting/Operating Pressure）與外傾角上限（Camber Limits），仍須以 FIA 2026 Technical Regulations 及當站賽會技術指導文件（Event Notes）為準。
