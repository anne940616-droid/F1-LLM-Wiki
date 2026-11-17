# F1 Hub — LLM Wiki（第十週作業實作專案）

這是依照課堂「先討論、後生成」建立的檔案型知識庫。需求訪談 8 題已完成並獲確認。

## 專案狀態
- 已建立 `AGENTS.md`、資料夾與來源索引。
- `raw/` 收錄有來源的 **研究筆記**，不是完整下載的原文或 FIA PDF；請勿把它們誤稱為完整原文 ingest。
- `scripts/ingest.py` 可以從 source manifest 產生 Wiki 來源頁與 log，`scripts/check_wiki.py` 會輸出檢查紀錄。
- `wiki/topics/` 有本輪來源支援的正式條目；另有 49 題待補充目錄。
- `slides/` 尚未開始正式生成，以符合「先建 wiki 再做簡報」順序。

## 執行
```bash
python scripts/ingest.py
python scripts/check_wiki.py
```

正式匯入原文之前，應下載獲授權可存放的資料並更新 `raw/`，不要直接複製整篇版權文章。當前官方規則版本應持續依 FIA 列表重新確認。
