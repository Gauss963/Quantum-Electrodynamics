import re
from pathlib import Path
import collections
for c in range(1,15):
 s=Path(f'chapter{c}.tex').read_text()
 for j,l in enumerate(s.splitlines(),1):
  if l.startswith('% Source PDF '):p=int(l.split()[-1])
  for key,expr in [('sub',r'[_^]\{?[^{}]{0,4}\\ii\b'),('rep',r'([+\-]|\\times|=)\s*(?:\\right\.)?\s*\\\\\s*&?\s*(?:\\[a-z]+\b[. ]*|\{\})*\s*\1'),('dif',r'(?<![\\a-zA-Z])d(?:[ptksxyzwrvqEuVTPXQ]|\\(?:sigma|tau|phi|varphi|omega|Omega|varepsilon|delta|theta|mathbf))\b|(?<![\\a-zA-Z])d\^[234]'),('el',r'\b[eE][1l]\b')]:
   for m in re.finditer(expr,l):
    if key=='sub' and not re.search(r'_\{?[a-zA-Z ]{0,4}\\ii',m[0]):continue
    print(key,c,p,j,l[m.start()-min(30,m.start()):m.end()+28])
