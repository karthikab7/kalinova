import csv, importlib.util, json, unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('report',ROOT/'demo/make_report.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
class ReportTests(unittest.TestCase):
 def test_known_totals_and_published_snapshot(self):
  raw=(ROOT/'demo/weekly_test_log.csv').read_bytes();r=m.load_report(raw,'weekly_test_log.csv');t=r['totals']
  self.assertEqual((t['records'],t['unique_ids'],t['completed'],t['passed'],t['failed'],t['unresolved']),(12,11,11,9,2,1))
  self.assertAlmostEqual(t['pass_rate'],900/11)
  self.assertEqual((t['audit_entries'],t['records_with_issues']),(7,6))
  self.assertEqual([r['row'] for r in r['records'] if r['normalised_result']=='PASS'],[2,3,5,6,7,8,10,11,13])
  self.assertEqual([x['pass_rate'] for x in r['by_line']],[100,200/3,200/3])
  self.assertEqual(r,json.loads((ROOT/'demo/report.json').read_text()))
  self.assertEqual(m.text_report(r),(ROOT/'demo/summary_output.txt').read_text())
 def test_duplicate_retention_and_row_event_count(self):
  r=m.load_report((ROOT/'demo/weekly_test_log.csv').read_bytes(),'x.csv')
  self.assertEqual([e['row'] for e in r['issues'] if e['code']=='duplicate_id'],[5,10])
  self.assertEqual(len(r['records']),12)
 def test_calendar_invalid_results_and_zero_denominator(self):
  r=m.calculate([dict(date='2026-02-30',line='A',unit_id='X',result='UNKNOWN',tester='')])
  self.assertIsNone(r['totals']['pass_rate']);self.assertEqual(r['totals']['completed'],0)
  self.assertEqual({e['code'] for e in r['issues']},{'date_format','result_missing_invalid','tester_missing'})
 def test_schema_errors(self):
  for raw in [b'other\n1',b'date,line,unit_id,result,tester\na,b,c,d']:
   with self.assertRaises(ValueError):m.load_report(raw,'x.csv')
if __name__=='__main__':unittest.main()
