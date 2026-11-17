from pathlib import Path
import json,re,datetime
R=Path(__file__).resolve().parents[1]
sources=json.loads((R/'raw/source_manifest.json').read_text(encoding='utf8'))
checks={
 'at_least_five_source_notes':len(sources)>=5,
 'source_urls_https':all(s.get('url','').startswith('https://') for s in sources),
 'source_has_scope_and_status':all(s.get('scope_warning') and s.get('status') and s.get('season') for s in sources),
 'source_files_exist':all((R/'wiki/sources'/f'{s["source_id"]}.md').exists() for s in sources),
 'source_index_exists':(R/'wiki/index.md').exists(),
 'topics_have_source_links':all(re.search(r'\[S\d{2}\]', p.read_text(encoding='utf8')) for p in (R/'wiki/topics').glob('*.md')),
 'agents_md_present':(R/'AGENTS.md').exists(),
 'ingest_log_present':(R/'wiki/log.md').exists(),
}
report={'checked_at':datetime.datetime.now().isoformat(timespec='seconds'),'checks':checks,'passed':sum(checks.values()),'total':len(checks),'note':'只有本地靜態檢查已執行。未宣稱已完成瀏覽器、手機或獨立 AI 審查。'}
(R/'reports/ingest_lint_report.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf8')
print(json.dumps(report,ensure_ascii=False,indent=2))
raise SystemExit(0 if all(checks.values()) else 1)
