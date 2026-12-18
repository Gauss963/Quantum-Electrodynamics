from config import *
import collections
chars=collections.Counter()
cmd=collections.Counter()
for i in range(1,15):
 s=(root/texfile(i)).read_text()
 t=final(s)
 tags=re.findall(r'\\tag\{([^}]+)\}',t)
 print(i,len(tags),t.count(r'\section{'),t.count(r'\problem '),t.count(r'\solution '),t.count(r'\scshape Problem}'),t.count(r'\fn{'))
 for n in range(sp.index(starts[i])+1, sp.index(starts[i+1])+1 if i<14 else 145):
  numbers=[int(x) for x in re.findall(fr'\\tag\{{{n}\.(\d+)[a-z]?\}}',s)]
  if not numbers or sorted(set(numbers))!=list(range(1,max(numbers)+1)):print(n,numbers)
 for j,l in enumerate(t.splitlines(),1):
  if l.startswith('% Source'):page=int(l.split()[-1])
  if l.count('{')!=l.count('}') and not r'\fn' in l and not l.endswith('}'):print('brackets',i,page,j,l[:60])
  if r'\tag' in l and l.count(r'\tag')>1:print('multi',i,page,j,re.findall(r'\\tag\{([^}]+)\}',l))
 chars.update(c for c in s if ord(c)>127)
 cmd.update(re.findall(r'\\[a-zA-Z]+',s))
print(chars)
print(' '.join(sorted(cmd)))
