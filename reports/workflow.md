# F1 LLM Wiki & Slide Generation — Workflow / Graph 規範與實際執行架構

本文件依據專案《AGENTS.md》之規範，使用 Mermaid 圖表完整繪製本專案由「資料蒐集、來源查核、Ingest、Wiki 條目建構、檢查迴圈，到教學簡報生成與瀏覽器測試」的實際運作 Graph，並詳細定義各檢查節點之失敗返回路徑，以及區分「已實際執行流程」與「未來建議改善流程」。

---

## 1. 完整 Workflow / Graph (Mermaid 圖表)

```mermaid
flowchart TD
    %% 階段 1：資料取得與來源核實
    subgraph S1["階段一：資料取得與來源查核"]
        A["1. 官方來源探索與筆記整理<br>(F1/Pirelli/FIA)"] --> B["2. 登錄 raw/source_manifest.json<br>(必備 source_id, url, season, scope)"]
        B --> C{"檢查節點 G1<br>來源基礎驗證"}
        C -- "未滿5筆 / URL非HTTPS / 缺少欄位" --> A
        C -- "通過 G1" --> D["3. 產出 wiki/sources/Sxx.md<br>(禁止未授權全文轉載，記錄查核摘要)"]
    end

    %% 階段 2：Wiki 主題知識庫建置
    subgraph S2["階段二：Wiki 知識庫建構與 Ingest"]
        D --> E["4. 提煉 wiki/topics/*.md<br>(主張標註 [Sxx]，保留衝突與邊界)"]
        E --> F["5. 維護 wiki/index.md 與 wiki/log.md<br>(建立全站主索引與 append-only 日誌)"]
        F --> G{"檢查節點 G2<br>check_wiki.py 靜態檢核"}
        G -- "失敗 (如無[Sxx]或漏檔)" --> E
        G -- "通過 G2 (8/8 通過)" --> H{"門檻判斷 G3<br>簡報啟動條件"}
        H -- "直接相關來源不足 3 筆<br>或有未解衝突" --> P1["暫停簡報製作<br>(退回補充來源)"]
        P1 --> A
    end

    %% 階段 3：教學簡報大綱與逐頁設計
    subgraph S3["階段三：簡報大綱與證據映射"]
        H -- "通過 G3 (來源足夠且無衝突)" --> I["6. 規劃 12 頁大綱 slides/outline.md<br>(確立每頁教學主題與 Evidence Cards)"]
        I --> J["7. 建立來源矩陣 slides/sources.md<br>(雙向追溯驗證)"]
        J --> K{"檢查節點 G4<br>大綱覆蓋率審查"}
        K -- "發現頁面無官方來源支撐" --> I
    end

    %% 階段 4：HTML 實作與編譯
    subgraph S4["階段四：HTML 簡報實作與功能整合"]
        K -- "通過 G4 (100% 覆蓋)" --> L["8. 生成 slides/index.html<br>(雜誌排版、深淺色、Canvas圖表、測驗)"]
        L --> M{"檢查節點 G5<br>靜態代碼與正則覆蓋稽核"}
        M -- "頁數非12頁 / 漏標[Sxx]" --> L
        M -- "通過 G5 (exact_12_slides, 100% citations)" --> N["9. 產出 reports/slide_coverage_report.json"]
    end

    %% 階段 5：環境渲染與瀏覽器測試
    subgraph S5["階段五：瀏覽器實機測試與驗證"]
        N --> O["10. 執行 scripts/test_browser.py<br>(Headless Chrome 跨視窗渲染測試)"]
        O --> P{"檢查節點 G6<br>瀏覽器渲染與 DOM 檢驗"}
        P -- "DOM錯誤 / 截圖異常 / 腳本中斷" --> L
        P -- "通過 G6 (Desktop + Mobile 通過)" --> Q["11. 產出 reports/browser_test_report.json"]
        Q --> R["12. 歸檔執行報告與檢討反思<br>(workflow.md, reflection.md, execution_report.md)"]
    end

    %% 樣式設定
    classDef checkNode fill:#fff2cc,stroke:#d6b656,stroke-width:2px,color:#000;
    classDef passNode fill:#d5e8d4,stroke:#82b366,stroke-width:2px,color:#000;
    classDef stopNode fill:#f8cecc,stroke:#b85450,stroke-width:2px,color:#000;
    class C,G,H,K,M,P checkNode;
    class R passNode;
    class P1 stopNode;
```

---

## 2. 核心迴圈 (Loops)、檢查節點與失敗返回路徑

在《AGENTS.md》的指導原則下，系統採取**「最小回退、局部修正、最多三輪」**原則，任何錯誤都不直接全盤推翻重來，而是退回至最近且直接相關的可修正節點：

| 檢查節點代號 | 節點名稱 | 檢驗條件與標準 | 失敗時的處置與返回路徑 (Fallback Loop) |
| :--- | :--- | :--- | :--- |
| **G1** | **來源基礎檢核** | 1. 來源筆記至少 5 筆<br>2. 網址必須為合法 `https://`<br>3. 必填 `season`, `scope_warning`, `status` | 退回至「步驟 1：來源整理」，補齊欄位與官方網址，不產生未經檢驗的 Sxx 檔案。 |
| **G2** | **知識庫靜態檢核** | 執行 `scripts/check_wiki.py`，驗證 8 項全數通過：<br>- 索引檔案存在<br>- 每個主題必須包含 `[Sxx]` 引用<br>- 日誌與 AGENTS.md 齊全 | 退回至「步驟 4：Wiki 條目提煉」，修正未加引用標記之主張或補全缺失之關聯檔案。 |
| **G3** | **簡報前置門檻** | 1. 與教學問題直接相關的已核實來源不少於 3 筆<br>2. 核心衝突已獲標記（無未解衝突） | **強制暫停簡報生成**。退回「步驟 1」補足來源並在 Wiki 標註衝突與適用年份後才允許啟動簡報階段。 |
| **G4** | **大綱覆蓋率審查** | 比對 `slides/outline.md` 與 `slides/sources.md`：<br>每一頁必須具備至少 1 筆官方來源支撐 | 退回「步驟 6：大綱規劃」，刪除或整併缺乏依據的頁面，嚴禁無來源憑空宣稱。 |
| **G5** | **簡報結構稽核** | 執行自動化覆蓋稽核：<br>1. 頁數是否剛好符合目標（本專案為 12 頁）<br>2. 12 頁是否頁頁具備 `[Sxx]` 標籤<br>3. 來源覆蓋率是否為 100% | 退回「步驟 8：HTML 實作」，補足漏標之引用或微調頁面結構，不重做整體樣式。 |
| **G6** | **瀏覽器渲染檢驗** | 執行 `scripts/test_browser.py`：<br>1. Desktop (1440x900) 成功渲染截圖<br>2. Mobile (375x812) 響應式佈局成功<br>3. DOM 核心元素（Canvas, Quiz, Selector, Modal）完整掛載 | 退回「步驟 8：HTML 實作」，修正 CSS 響應斷點或 JavaScript 生命週期載入問題。 |

---

## 3. 已實際執行流程 vs 未來建議改善流程

### (A) 已實際執行之流程 (Implemented & Verified)
1. **結構化 Ingest 流程：**
   - 建立了包含 8 筆來源之 `raw/source_manifest.json`。
   - 經由 `scripts/ingest.py` 產生結構化來源筆記 `wiki/sources/S01.md` 至 `S08.md`。
   - 建立 5 篇核心入門主題條目，均標註來源限制與衝突說明（如 S03/S04 不含 Overcut，由 S05 支持）。
2. **門檻把關與靜態 Lint：**
   - 執行 `scripts/check_wiki.py` 進行 8 項本機靜態合規檢驗，確認全部通過（8/8）。
   - 保留 `wiki/log.md` 追蹤紀錄。
3. **證據驅動簡報製作：**
   - 先行確立 `slides/outline.md` 與 `slides/sources.md` 雙向映射表。
   - 完成 12 頁響應式教學簡報 `slides/index.html`，整合深淺色切換、Canvas 衰退模擬器、互動輪胎選擇器、進站戰術面板與即時診斷測驗。
4. **正則覆蓋稽核與真實瀏覽器測試：**
   - 執行腳本檢核 12 頁之 `[Sxx]` 標註，確認 8 筆來源 100% 覆蓋。
   - 呼叫真實 Google Chrome (Headless) 執行 1440x900 與 375x812 實際頁面渲染，產出完整截圖與 DOM 檢驗報告 `reports/browser_test_report.json`。

### (B) 未來建議改善之流程 (Proposed for Future Iterations)
1. **多代理人隔離事實審查 (Independent LLM Fact-Checking)：**
   - *現狀限制：* 目前事實審查係由主助理於同一環境下比對原始來源與主張。
   - *改善方案：* 引入獨立對話的 Critic Subagent，在「無本對話歷史」且僅提供 `wiki/sources/` 與 `slides/index.html` 的情境下，執行盲測驗證，防止潛在認知偏差。
2. **自動化 FIA 官方規章 Diff 追蹤 (Automated Regulatory Tracking)：**
   - *現狀限制：* S07 目前僅索引 2026 Issue 09 (Sporting) 與 Issue 21 (Technical) 版本號，未逐條自動比對 PDF 內文差異。
   - *改善方案：* 開發 PDF 條文變更監聽腳本，當 FIA 官網釋出新 Issue 時，自動比對章節修訂處並標示「待更新條目」。
3. **CI/CD 自動化端對端測試整合 (Automated Visual Regression Testing)：**
   - *現狀限制：* 瀏覽器測試目前為手動執行腳本輸出至本機暫存檔。
   - *改善方案：* 整合至 GitHub Actions / GitLab CI，於每次 PR 提交時自動執行視覺回歸測試（Pixelmatch），比對投影片在各版本間之渲染差異。
