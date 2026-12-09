"""Reproducible synthetic report. Standard library; import-safe calculation functions."""
import argparse
import csv
from datetime import date
import hashlib
import io
import json
from pathlib import Path

FIELDS=['date','line','unit_id','result','tester']
POLICY={
 'pass_rate':'PASS / (PASS + FAIL), using completed records only; missing/invalid results excluded from this denominator.',
 'duplicates':'All input records retained. Each duplicate-ID occurrence is flagged; no automatic deduplication. Metrics are record counts, not unique-unit yield.',
 'validation':'Audit entries are row-level check events, including normalisation notices. One record may have more than one entry.',
 'dates':'Exact YYYY-MM-DD and valid calendar date required; invalid dates are retained and flagged, not guessed.',
 'scope':'Synthetic CSV-export demonstration only. Excel/Sheets connections and business-specific rules are pilot scope.'}

def calculate(rows):
    counts={}
    for r in rows:
        uid=r['unit_id'].strip()
        if uid:counts[uid]=counts.get(uid,0)+1
    records=[];issues=[]
    for n,raw in enumerate(rows,2):
        r={k:str(raw.get(k) or '') for k in FIELDS}
        result=r['result'].strip().upper()
        checks=[]
        try:
            parsed=date.fromisoformat(r['date'])
            if parsed.isoformat()!=r['date']:raise ValueError
        except ValueError:checks.append(('date_format','Date is not a valid YYYY-MM-DD calendar date.'))
        if not r['tester'].strip():checks.append(('tester_missing','Tester is missing.'))
        if result not in ('PASS','FAIL'):checks.append(('result_missing_invalid','Result is missing or invalid; excluded from completed-record denominator.'))
        elif result!=r['result']:checks.append(('result_normalised',f"Result {r['result']!r} normalised to {result}."))
        uid=r['unit_id'].strip()
        if not uid:checks.append(('unit_missing','Unit ID is missing.'))
        elif counts[uid]>1:checks.append(('duplicate_id',f"Unit {uid} appears {counts[uid]} times; this record is retained for review."))
        if not r['line'].strip():checks.append(('line_missing','Line is missing.'))
        events=[dict(row=n,code=code,message=message) for code,message in checks]
        issues.extend(events)
        records.append({**r,'row':n,'line':r['line'].strip() or '(missing)','normalised_result':result if result in ('PASS','FAIL') else 'UNRESOLVED','issues':events})
    def summary(group):
        passed=sum(r['normalised_result']=='PASS' for r in group)
        failed=sum(r['normalised_result']=='FAIL' for r in group)
        completed=passed+failed
        return dict(records=len(group),unique_ids=len({r['unit_id'].strip() for r in group if r['unit_id'].strip()}),completed=completed,passed=passed,failed=failed,unresolved=len(group)-completed,pass_rate=100*passed/completed if completed else None,audit_entries=sum(len(r['issues']) for r in group),records_with_issues=sum(bool(r['issues']) for r in group))
    return dict(data_kind='synthetic',policy=POLICY,records=records,issues=issues,totals=summary(records),by_line=[dict(line=line,**summary([r for r in records if r['line']==line])) for line in sorted({r['line'] for r in records})])

def load_report(raw,filename):
    reader=csv.DictReader(io.StringIO(raw.decode('utf-8-sig'),newline=''))
    if reader.fieldnames!=FIELDS:raise ValueError('Expected exact CSV header: '+','.join(FIELDS))
    rows=list(reader)
    if any(None in r or any(v is None for v in r.values()) for r in rows):raise ValueError('Every CSV record must have exactly five fields.')
    report=calculate(rows)
    report['source']=dict(filename=Path(filename).name,sha256=hashlib.sha256(raw).hexdigest(),row_numbers='CSV record number including header as row 1')
    return report

def text_report(report):
    out=['SYNTHETIC EXAMPLE — record-based report','line,records,completed,pass,fail,missing_or_invalid,pass_rate_completed']
    rate=lambda n:'not available' if n is None else f'{n:.1f}%'
    for s in report['by_line']:
        out.append(f"{s['line']},{s['records']},{s['completed']},{s['passed']},{s['failed']},{s['unresolved']},{rate(s['pass_rate'])}")
    t=report['totals']
    out.extend(['',f"Overall: {t['records']} records; {t['unique_ids']} unique IDs; {t['completed']} completed; {t['passed']} PASS; {t['failed']} FAIL; {t['unresolved']} missing/invalid; completed-record pass rate {rate(t['pass_rate'])}.",f"{t['audit_entries']} row-level audit entries across {t['records_with_issues']} records:"])
    out.extend(f" - row {e['row']}: {e['message']}" for e in report['issues'])
    out.extend(['',*POLICY.values(),f"Input SHA-256: {report['source']['sha256']}"])
    return '\n'.join(out)+'\n'

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('input',nargs='?',default=str(Path(__file__).with_name('weekly_test_log.csv')))
    p.add_argument('--write',action='store_true',help='Write report.json and summary_output.txt beside this script')
    args=p.parse_args();raw=Path(args.input).read_bytes();report=load_report(raw,args.input)
    text=text_report(report);print(text,end='')
    if args.write:
        dest=Path(__file__).parent
        (dest/'report.json').write_text(json.dumps(report,indent=2,allow_nan=False)+'\n')
        (dest/'summary_output.txt').write_text(text)
