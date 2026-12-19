from config import *
from collections import Counter
import unicodedata
def words(s):
 s=unicodedata.normalize("NFKD",s.replace('–',' ')).encode('ascii','ignore').decode().lower()
 return re.findall('[a-z]{3,}',s)
d=fitz.open('main.pdf');ns=d.resolve_names()
from difflib import SequenceMatcher
for n in range(15,662):
 ls=(root/'layer'/f'{n:03d}.txt').read_text().splitlines()
 a=words('\n'.join(ls[2:]))
 p=ns[f'original.{n-14}']['page']
 t=ns[f'original.{n-13}']['page'] if n<661 else 522
 b=words('\n'.join(d[j].get_text() for j in range(p-1,t+2)))
 m=SequenceMatcher(None,a,b,autojunk=False)
 for op,i,j,l,r in m.get_opcodes():
  if op!='equal' and j-i>=5 and len(set(a[i:j])-set(b))>=3:print(n,op,' '.join(a[i:j])[:175])
