from pathlib import Path
import re,json,hashlib,difflib
out=Path(__file__).resolve().parent
root=out/'inputs'
base=(root/'archive/v30/nonuniform_coverage_theorem_notes_v30.tex').read_text()
def line(text,offset): return text.count('\n',0,offset)+1
def get_statements(text):
 out={}
 pat=r'\\begin\{(theorem|lemma|proposition|corollary)\}(?:\[([^\]]*)\])?(.*?)\\end\{\1\}'
 for m in re.finditer(pat,text,re.S):
  lab=re.search(r'\\label\{([^}]+)\}',m.group(3))
  key=lab.group(1) if lab else 'UNLABELLED: '+str(m.group(2))
  out[key]={'kind':m.group(1),'title':m.group(2),'line':line(text,m.start()),'end_line':line(text,m.end()),'text':m.group(0)}
 return out
b=get_statements(base)
rows=[];used=set()
for stem in ['gamma_mds_active_uniform','terminal_cloud_staircase']:
 s=(root/(stem+'.tex')).read_text(); d=get_statements(s)
 for label,cur in d.items():
  old=b.get(label)
  if old: used.add(label)
  status='identical' if old and old['text']==cur['text'] else 'changed' if old else 'new/relabeled'
  row={'paper':stem,'label':label,'title':cur['title'],'source_line':cur['line'],'source_end_line':cur['end_line'],'v30_line':old['line'] if old else None,'v30_end_line':old['end_line'] if old else None,'status':status}
  rows.append(row)
  print(stem.split('_')[0],label,cur['line'],row['v30_line'],status)
  if status=='changed':
   (out/('diff_'+label.replace(':','_')+'.txt')).write_text(''.join(difflib.unified_diff(old['text'].splitlines(True),cur['text'].splitlines(True),fromfile='v30',tofile=stem)))
print('COUNTS',len(b),len(rows));print('OMITTED')
for label,old in b.items():
 if label not in used:print(label,old['line'],old['title'])
(out/'statement_comparison.json').write_text(json.dumps({'rows':rows,'v30_statements_absent_by_label':[{k:v for k,v in b[label].items() if k!='text'}|{'label':label} for label in b if label not in used]},indent=2)+'\n')
# The October manifest pins the bytes of the conversation attachment.
manifest=json.loads((out/'audit_manifest.json').read_text())
v30=next(entry for entry in manifest['files'] if entry['path'].startswith('archive/v30/'))
assert hashlib.sha256((root/v30['path']).read_bytes()).hexdigest()==v30['sha256']
print('ORIGINAL V30 HASH MATCHED')
