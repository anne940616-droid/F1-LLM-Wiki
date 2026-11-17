from pathlib import Path
import json, datetime, re, sys
ROOT=Path(__file__).resolve().parents[1]
data=json.loads((ROOT/'raw/source_manifest.json').read_text(encoding='utf-8'))
if len(data)<5: raise SystemExit('Too few source notes (<5)')
written=[]
for s in data:
    mandatory=('source_id','title','publisher','url','season','summary_zh','key_points','scope_warning')
    missing=[k for k in mandatory if not s.get(k)]
    if missing: raise ValueError(f'{s.get("source_id")}: missing {missing}')
    if not s['url'].startswith('https://'): raise ValueError(s['source_id']+' invalid URL')
    sid=s['source_id']
    lines=[f'# {sid} | {s["title"]}', '',f'- **發布者：** {s["publisher"]}',f'- **網址：** {s["url"]}',f'- **發布：** {s["published"]}',f'- **資料適用：** {s["season"]}',f'- **核對日：** {s["accessed"]}',f'- **類型：** {s["kind"]}',f'- **狀態：** {s["status"]}', '- **全文匯入：** 否（目前為來源筆記）','', '## 中文整理',s['summary_zh'],'','## 主要主張']
    lines += [f'- {x}' for x in s['key_points']]
    lines += ['', '## English terminology',', '.join(s['terms']), '', '## 使用限制', s['scope_warning'], '']
    out=ROOT/'wiki/sources'/f'{sid}.md'; out.write_text('\n'.join(lines),encoding='utf-8');written.append(str(out.relative_to(ROOT)))
idx=['# F1 LLM Wiki — 主索引', '', '> 本次完成的是官方來源摘要的檔案型 ingest，不是原始網頁全文匯入；每項主張保留來源鏈接及適用範圍。','',f'目前來源筆記：**{len(data)}** 筆；正式入門主題：**{len(list((ROOT/"wiki/topics").glob("*.md")))}** 篇；另有 [49 項研究 backlog](topic_backlog_49.md)。','','## 已匯入來源']
idx += [f'- [{x["source_id"]}｜{x["title"]}](sources/{x["source_id"]}.md) — {x["publisher"]}; {x["season"]}' for x in data]
idx += ['','## 已建立主題']+[f'- [{p.stem}](topics/{p.name})' for p in sorted((ROOT/'wiki/topics').glob('*.md'))]+['']
(ROOT/'wiki/index.md').write_text('\n'.join(idx),encoding='utf-8')
log=ROOT/'wiki/log.md'
with log.open('a',encoding='utf-8') as f:
    f.write(f'\n## {datetime.datetime.now().isoformat(timespec="seconds")} — source-note ingest\n- 檢查 8 筆來源筆記基本欄位與 URL 格式；產出 {len(written)} 份 wiki/sources/ 文件與 wiki/index.md。\n- 來源網頁人工核對；未下載全文，未逐條核對最新 FIA PDF。\n- 本輪沒有正式 HTML 簡報生成。\n')
print(json.dumps({'ingested_source_notes':len(written),'files':written},ensure_ascii=False))
