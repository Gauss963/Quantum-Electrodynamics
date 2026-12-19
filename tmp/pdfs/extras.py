from config import *
import unicodedata,collections,difflib
def normalize(s):
 s=unicodedata.normalize('NFKD',s).encode('ascii','ignore').decode().lower()
 return re.findall('[a-z]{4,}',re.sub('- *\n','',s))
a=collections.Counter();b=collections.Counter();w={}
for n in range(1,667):
 s=(root/'layer'/f'{n:03d}.txt').read_text()
 a.update(normalize(s)); w.update({x:n for x in normalize(s)})
d=fitz.open('main.pdf')
for p in d:b.update(normalize(p.get_text()))
r=[(v,x,w[x]) for x,v in (a-b).items() if not b[x] and v>=2]
print(sorted(r,reverse=True)[:60])
print('diff',[(x,v,a[x],b[x]) for x,v in (a-b).most_common(25)])
print('new',[(x,v) for x,v in (b-a).most_common(30)])
print('other',[(x,w[x]) for x,v in (a-b).items() if not b[x] and len(x)>=11][:90])
print('index',[(i,d[i-1].get_text()[-95:]) for i in range(525,529)])
