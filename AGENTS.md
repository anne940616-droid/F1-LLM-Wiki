# F1 LLM Wiki — Agent Operating Rules

## Mission
建立可供 AI 檢索、教學簡報、賽事分析、問答和互動網站共用的 F1 知識庫。本次第十週作業先落實至少五份來源筆記的 ingest 與可追溯的流程；未來擴充 49 個主題。

## Audience, language, tone
- 主要讀者：AI 代理；次要讀者：希望了解 F1 的一般讀者和專題研究者。
- 繁體中文說明搭配英文專業術語，保留來源英文名稱與關鍵語句，不自動宣稱翻譯為正式規則文字。
- 文字自然、具體、避免套話。引用不可憑空生成，不能假裝看過未讀內容。

## Source priority
1. FIA 已生效且適用之賽季及版本的規則（規範性問題）
2. Pirelli 官方輪胎公告（輪胎選擇、配方）與 F1 官方資訊（教學與賽事）
3. 專業媒體分析（明確標示為分析而非正式規則）
4. 歷史文章、資料集與影音（核實賽季、授權和取得時間）
- 發布最新不一定代表適用日期最新。不同說法要保留 conflict，無法判斷則標待確認，不能自行補數字。
- 重要數字與規則：必附 source_id、連結、適用日期/賽季、文件版本或章節（若已查到）。
- 不可全文重製受版權保護的新聞文章；raw/ 允許存來源短摘與自行整理筆記及來源連結，必須標示非完整原文。圖片影片僅記錄來源與授權狀況。

## Ingest workflow (MUST)
1. 將資料登錄到 raw/source_manifest.json；一筆一個 source_id；每筆含 title、publisher、url、published、season、accessed、kind、summary_zh、terms、key_points、scope_warning、status。
2. 先檢查來源網址、適用年份、主張有無證據與衝突，再產生 wiki/sources/Sxx.md；不通過就不匯入正式條目。
3. wiki/topics/ 的主張標記 [Sxx]；wiki/index.md 維護來源與條目連結；wiki/log.md 以 append-only 記錄動作和結果。
4. 再做簡報時只能依 wiki/ 的已檢查內容，不得直接根據常識或未匯入網址補內容。

## Loop / graph rules
- graph: 取得→來源檢查→整理→ingest→引用與覆蓋率檢查→大綱→逐頁→HTML→靜態檢查→人工瀏覽器確認。
- 每個節點出錯只退回最近的可修正節點，不整份重做；最多 3 輪。
- 條件：來源不足 3 筆與教學問題直接相關時暫停簡報；關鍵衝突未解決時暫停發布。
- 靜態 lint 以 scripts/check_wiki.py 執行。HTML 實際瀏覽器 / 手機測試未執行不得寫成通過。
- AI 事實審查應由新對話、僅提供來源與成品執行；不可假稱已經獨立審查。

## Completion criteria
- >=5 筆有可追溯網址的已匯入來源筆記；每筆都有索引和記錄
- 每個正式主題具至少一個來源引用，年份限制與查核註記
- 作業版 HTML 8–15 頁，每頁有對應 Wiki 證據；不造假實測數據
- 執行腳本輸出 JSON 報告；記錄錯誤、修正和未完成項目

## Future expansion
- 手動與批次匯入；未來新增自動更新，但外部資料只能經核對才發布。
- 長期目錄包含 49 個主題，未蒐證的主題只能標「待深入匯入」。
