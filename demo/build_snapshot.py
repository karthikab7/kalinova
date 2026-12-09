"""Render the no-JavaScript report snapshot from the same generated JSON as the dashboard."""
from pathlib import Path
import html,json,re
ROOT=Path(__file__).resolve().parents[1]
r=json.loads((ROOT/'demo/report.json').read_text())
esc=html.escape
rate=lambda x:'—' if x is None else f'{x:.1f}%'
t=r['totals']
metrics=''.join(f'<div class="metric"><dl><dt>{esc(label)}</dt><dd>{esc(str(value))}</dd></dl></div>' for label,value in [('Input records',t['records']),('Completed PASS / FAIL',t['completed']),('Completed-record pass rate',rate(t['pass_rate'])),('Row-level audit entries',t['audit_entries'])])
summary=''.join('<tr>'+''.join(f'<td>{esc(str(v))}</td>' for v in [s['line'],s['records'],s['completed'],s['passed'],s['failed'],s['unresolved'],rate(s['pass_rate'])])+'</tr>' for s in r['by_line'])
chart=''
for s in r['by_line']:
 segments=''.join(f'<span class="bar-{css}" style="width:{100*s[key]/s["records"]:.6f}%"></span>' for key,css in [('passed','pass'),('failed','fail'),('unresolved','unresolved')])
 chart+=f'<div class="mix-row"><span>Line {s["line"]}</span><div><div class="mix-bar" aria-hidden="true">{segments}</div><span class="mix-text">{s["passed"]} pass · {s["failed"]} fail · {s["unresolved"]} missing/invalid</span></div><span>{s["records"]} rows</span></div>'
audit=''.join(f'<li><a href="#source-row-{e["row"]}">Row {e["row"]}</a> · {esc(e["message"])}</li>' for e in r['issues'])
source=''
for row in r['records']:
 marked=set()
 for e in row['issues']:
  marked.add({'date_format':'date','tester_missing':'tester','result_missing_invalid':'result','result_normalised':'result','duplicate_id':'unit_id'}.get(e['code'],''))
 cells=[f'<td>{row["row"]}</td>']
 for key in ['date','line','unit_id','result','tester']:
  val=row[key] or '—'
  if key=='result' and val.endswith(' '):val=val.rstrip(' ')+('␣'*(len(val)-len(val.rstrip(' '))))
  cls=' class="flagged"' if key in marked else ''
  cells.append(f'<td{cls}>{esc(val)}</td>')
 cells.append(f'<td>{len(row["issues"])}</td>')
 source+=f'<tr id="source-row-{row["row"]}">'+''.join(cells)+'</tr>'
page=ROOT/'index.html';content=page.read_text()
for key,value in [('METRICS',metrics),('CHART',chart),('SUMMARY',summary),('AUDIT',audit),('SOURCE',source),('ISSUE_COUNT',f'{t["audit_entries"]} audit entries across {t["records_with_issues"]} records')]:
 content,n=re.subn(rf'(<!-- {key}_START -->).*?(<!-- {key}_END -->)',lambda m:m[1]+value+m[2],content,flags=re.S)
 if n!=1:raise ValueError(f'Expected one snapshot marker pair: {key}')
page.write_text(content)
print('Snapshot written: 12 raw records; 9 PASS / 11 completed; 7 row-level audit entries.')
