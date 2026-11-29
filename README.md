# F1 Strategy Lab — LLM Wiki

**Why F1 Is More Than Speed**

F1 輪胎與比賽策略入門｜生成式 AI 第十週實作專案

## 專案介紹

本專案以 Formula 1 為主題，透過 LLM Wiki 建立具有來源依據的知識庫，再將知識庫內容轉化為適合初學者閱讀的互動式 HTML 教學簡報。

採用課堂「先討論、後生成」的方式，從需求訪談、資料蒐集、來源查核到簡報製作，設計具有檢查與回饋迴圈的 Workflow。

## 專案成果

| 項目 | 完成成果 |
|---|---|
| 官方來源摘要 Ingest | 8 篇 |
| Wiki 正式知識條目 | 5 篇 |
| 未來研究主題 | 49 項 |
| 互動式教學簡報 | 12 頁 |
| 頁面引用覆蓋率 | 100% |
| Wiki 靜態檢查 | 8/8 通過 |
| 瀏覽器渲染與 DOM 檢查 | 3/3 通過 |

## 成果展示

- [互動式 HTML 教學簡報](https://anne940616-droid.github.io/F1-LLM-Wiki/slides/)
- [LLM Wiki 知識庫](wiki/index.md)
- [官方資料來源](wiki/sources/)
- [Wiki 知識條目](wiki/topics/)
- [Loop / Graph 流程設計](reports/workflow.md)
- [實際執行與檢查紀錄](reports/execution_report.md)
- [實作反思](reports/reflection.md)

## 教學簡報特色

- 賽車雜誌與策略數據分析的混合設計
- 深色與淺色模式切換
- 互動式輪胎配方選擇器
- 輪胎衰退模擬圖表
- Undercut / Overcut 策略比較
- 即時小測驗與答案解析
- 鍵盤翻頁、章節導覽及全螢幕模式
- 每頁保留可追溯至 Wiki 的來源引用

## Workflow / Graph

需求訪談 → 資料蒐集 → 來源查核 → Ingest → Wiki 建置 → 大綱規劃 → 來源對應 → HTML 生成 → 靜態檢查 → 瀏覽器測試 → 最終成果

在不同階段設置六個檢查節點，若未通過檢查，則返回相關步驟進行局部修正，減少不必要的重工。

## 專案架構

| 資料夾／檔案 | 用途 |
|---|---|
| raw/ | 原始來源研究筆記 |
| wiki/ | LLM Wiki 知識庫 |
| slides/ | HTML 簡報、大綱與來源對應 |
| scripts/ | Ingest 與自動化檢查程式 |
| reports/ | Workflow、執行紀錄與反思 |
| AGENTS.md | AI 工作流程及執行規範 |

## 資料來源與限制

資料主要來自 Formula 1、Pirelli 及 FIA 官方網站。本專案採用摘要式 Ingest，保留原始網址、適用年份及資料範圍，未直接轉載完整文章。

頁面引用覆蓋率代表每頁具備來源標註；瀏覽器測試涵蓋桌面與手機視窗渲染及 DOM 元件檢查。

本專案為課程教學用途，並非 Formula 1 官方網站。
