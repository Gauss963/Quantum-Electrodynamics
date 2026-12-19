from config import *
from collections import Counter
d=fitz.open('main.pdf');ns=d.resolve_names()
tags=[x for c in range(15) for x in re.findall(r'\\tag\{(.+?)\}',Path(texfile(c)).read_text())]
am=sorted((int(k.split('.')[1]),v) for k,v in ns.items() if k.startswith('AMS.'))
words=[p.get_text('words') for p in d]
errors=[]
for tag,(i,v) in zip(tags,am):
 j=v['page'];y=d[j].rect.height-v['to'][1]
 w=[x for x in words[j] if x[4]=='('+tag+')' and x[2]>519 and abs(x[1]-y)<14]
 if len(w)!=1:errors.append((tag,i,j+1,round(y),[(round(x[1]-y),x[4]) for x in words[j] if x[2]>519 and x[4].startswith('(')]))
print('errors',len(errors),errors[:9])
print('main',len(d),len(am),len(tags),Counter(k.split('.')[0] for k in ns))
print('chapters',[(i+1,p.get_text()[-70:]) for i,p in enumerate(d) if i>=13 and len(words[i])<35][:30])
print('small',[(i+1,len(ws)) for i,ws in enumerate(words) if len(ws)<100])
print('links',Counter(a.get('nameddest','').split('.')[0] for p in d for a in p.get_links()))
print('figs',[(int(k),v) for k,v in re.findall(r'\\newlabel\{fig:(\d+)\}\{\{\d+\}\{(\d+)\}',(root/'verified/main.aux').read_text())])
for c in range(1,15):
 s=Path(texfile(c)).read_text()
 nums=[int(n) for n in re.findall(r'% Source PDF (\d+)',s)]
 print(c,len(nums),len(re.findall(r'\\tag\{(.+?)\}',s)),len(re.findall(r'^\\section',s,re.M)),len(re.findall(r'\\solution\b',s)),len(re.findall(r'\\qedgraph\{',s)),set(range(starts[c],starts[c+1]))-set(nums))
