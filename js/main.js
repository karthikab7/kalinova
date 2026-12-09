document.documentElement.classList.add('js');
const toggle=document.querySelector('.nav-toggle'),nav=document.querySelector('#nav-links');
if(toggle&&nav){toggle.addEventListener('click',()=>{const open=toggle.getAttribute('aria-expanded')!=='true';toggle.setAttribute('aria-expanded',String(open));nav.classList.toggle('open',open);});nav.addEventListener('click',e=>{if(e.target.closest('a')){toggle.setAttribute('aria-expanded','false');nav.classList.remove('open');}});document.addEventListener('keydown',e=>{if(e.key==='Escape'&&toggle.getAttribute('aria-expanded')==='true'){toggle.setAttribute('aria-expanded','false');nav.classList.remove('open');toggle.focus();}});}
const lineFilter=document.querySelector('#line-filter');
const rate=n=>n===null?'—':n.toFixed(1)+'%';
const totals=rows=>{const passed=rows.filter(r=>r.normalised_result==='PASS').length,failed=rows.filter(r=>r.normalised_result==='FAIL').length,completed=passed+failed;return {records:rows.length,completed,passed,failed,unresolved:rows.length-completed,pass_rate:completed?100*passed/completed:null,audit_entries:rows.reduce((n,r)=>n+r.issues.length,0),records_with_issues:rows.filter(r=>r.issues.length).length,unique_ids:new Set(rows.map(r=>r.unit_id.trim()).filter(Boolean)).size};};
function cell(text,tag='td'){const e=document.createElement(tag);e.textContent=String(text);return e;}
function metric(value,label){const div=document.createElement('div');div.className='metric';const dl=document.createElement('dl');dl.append(cell(label,'dt'),cell(value,'dd'));div.append(dl);return div;}
function summaryRow(s){const tr=document.createElement('tr');for(const v of [s.line,s.records,s.completed,s.passed,s.failed,s.unresolved,rate(s.pass_rate)])tr.append(cell(v));return tr;}
function chartRow(s){const row=document.createElement('div');row.className='mix-row';row.append(cell('Line '+s.line,'span'));const group=document.createElement('div'),bar=document.createElement('div');bar.className='mix-bar';bar.setAttribute('aria-hidden','true');for(const key of ['passed','failed','unresolved']){const segment=document.createElement('span');segment.className='bar-'+({passed:'pass',failed:'fail',unresolved:'unresolved'}[key]);segment.style.width=(s.records?100*s[key]/s.records:0)+'%';bar.append(segment);}const text=cell(`${s.passed} pass · ${s.failed} fail · ${s.unresolved} missing/invalid`,'span');text.className='mix-text';group.append(bar,text);row.append(group,cell(s.records+' rows','span'));return row;}
if(lineFilter){fetch(new URL('../demo/report.json',document.currentScript.src)).then(r=>{if(!r.ok)throw Error('Report unavailable');return r.json();}).then(report=>{
 if(report.data_kind!=='synthetic'||!Array.isArray(report.records))throw Error('Unexpected demo schema');
 let current;
 const render=()=>{const selection=lineFilter.value;const rows=report.records.filter(r=>selection==='ALL'||r.line===selection),t=totals(rows),groups=report.by_line.filter(s=>selection==='ALL'||s.line===selection);
 document.querySelector('#metrics').replaceChildren(metric(t.records,'Input records'),metric(t.completed,'Completed PASS / FAIL'),metric(rate(t.pass_rate),'Completed-record pass rate'),metric(t.audit_entries,'Row-level audit entries'));
 document.querySelector('#view-context').textContent=`${t.unique_ids} unique unit IDs · ${t.records_with_issues} records with audit entries · all selected input rows retained.`;
 document.querySelector('#summary-table tbody').replaceChildren(...groups.map(summaryRow));document.querySelector('#mix-chart').replaceChildren(...groups.map(chartRow));
 document.querySelector('#filter-label').textContent=selection==='ALL'?'All lines':'Line '+selection;
 document.querySelector('#issue-count').textContent=`${t.audit_entries} audit entries across ${t.records_with_issues} records`;
 const list=document.querySelector('#audit-list');list.replaceChildren();for(const r of rows)for(const e of r.issues){const li=document.createElement('li'),a=document.createElement('a');a.href='#source-row-'+e.row;a.textContent='Row '+e.row;a.addEventListener('click',()=>{document.querySelector('.source-details').open=true;});li.append(a,document.createTextNode(' · '+e.message));list.append(li);}
 if(!t.audit_entries)list.append(cell('No audit entries in this view.','li'));
 current={data_kind:'synthetic',source:report.source,filter:{line:selection},policy:report.policy,totals:t,by_line:groups,records:rows};
 document.querySelector('#demo-status').textContent='Interactive demo ready. Filters use the Python-generated report; no data are submitted.';};
 lineFilter.disabled=false;render();lineFilter.addEventListener('change',render);
 const download=document.querySelector('#download-view');download.disabled=false;download.addEventListener('click',()=>{const link=document.createElement('a'),url=URL.createObjectURL(new Blob([JSON.stringify(current,null,2)],{type:'application/json'}));link.href=url;link.download='kalinova-synthetic-view.json';link.click();setTimeout(()=>URL.revokeObjectURL(url),1000);});
 }).catch(()=>{document.querySelector('#demo-status').textContent='Interactive filter unavailable. The complete static report and source downloads remain available.';});}
