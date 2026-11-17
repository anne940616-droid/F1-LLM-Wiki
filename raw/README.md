# raw/ 說明

本資料夾保存官方來源的可追溯研究筆記與出處。依據專案《AGENTS.md》版權規範，不可全文重製受版權保護之商業新聞與文章；本資料夾保存來源短摘、關鍵技術規格與自行整理之結構化筆記，並清楚標示是否為完整原文。

## 來源狀態分類
- **第一批正式核實研究筆記 (`verified_official_article_notes`)**：
  - `S01`：F1 Tyre Guide（經官方即時頁面與 JSON-LD 詮釋資料核實，完整提取章節、2026 尺寸規格、配額與限制，存於 `raw/notes/S01_research_notes.md`）。
  - `S08`：F1 Sprint Beginner Guide（經官方即時頁面與 JSON-LD 詮釋資料核實，完整提取 2026 年 6 站賽曆、22 車淘汰制、SQ 規則與限制，存於 `raw/notes/S08_research_notes.md`）。
- **待進一步逐篇核實之摘要筆記 (`verified_source_summary_not_fulltext`)**：
  - `S02`–`S07`：目前保存初版摘要筆記與出處連結，待後續批次依序處理。

所有來源皆於 `source_manifest.json` 詳實記錄 `content_is_fulltext` 狀態與 `scope_warning`，不冒充已匯入未經授權之完整原文。
