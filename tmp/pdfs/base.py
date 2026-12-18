from config import *
import sys
c=int(sys.argv[0].rsplit('/c',1)[-1].split('.')[0])
raw=(root/texfile(c)).read_text()
pages={int(i):'% Source PDF '+i+'\n'+t for i,t in re.findall(r'% Source PDF (\d+)\n(.*?)(?=% Source PDF |\Z)',raw,re.S)}
assert list(pages)==list(range(starts[c],starts[c+1]))
def page(i,f):
 pages[i]=f(pages[i])
def edit(i,*pairs):
 for a,b in pairs:
  if a not in pages[i]:print('MISS',i,a[:80])
  pages[i]=pages[i].replace(a,b)
def line(n,v):
 l=raw.splitlines()[n-1]
 i=int(raw.splitlines()[0].split()[-1])+sum(a.startswith('% Source PDF') for a in raw.splitlines()[1:n])
 assert l and pages[i].count(l)==1,(n,i,l[:50])
 edit(i,(l,v(l) if callable(v) else v))
def common(s):
 s=s.replace(r'^\dagger','^+').replace(r'^{\dagger}','^+').replace(r'\text{tr}',r'\tr ').replace(r'\text{tr }',r'\tr ').replace(r'\text{Tr}',r'\Tr ').replace(r'\text{const}',r'\const ').replace(r'\text{sin}',r'\sin ').replace(r'\text{cos}',r'\cos ')
 s=re.sub(r'(?<!\\emph\{)\b(QM|ECM|Fields|Mechanics|PK)(?=, \\S)',r'\\emph{\1}',s)
 s=re.sub(r'(?<![a-zA-Z\\])e\^(?=\{[+-]?\\ii\b)',r'\\e^',s)
 s=re.sub(r'(?<![a-zA-Z\\])i(?=\\(?:hat|partial|delta|gamma|alpha|hbar|chi|sigma|beta|varepsilon|epsilon|eta|mathbf|bm|varphi)\b|[kp][x_]|0\b)',r'\\ii ',s)
 s=s.replace('\u00a0',' ')
 s=re.sub(r' {3,}',r' ',s)
 s=s.replace(r'\epsilon',r'\varepsilon')
 s=re.sub(r'\\sqrt\{\((\d+\\(?:omega|pi))\)\}',r'\\sqrt{\1}',s)
 s=re.sub(r'\\S\{\}(\d+)-(\d+)',r'\\S{}\1--\2',s)
 s=re.sub(r'\\(?:text|operatorname)\{(sin|cos|tan|cot|log|exp|lim|max|min|ln|tanh|sinh|cosh)\s*\}',r'\\\1 ',s)
 s=s.replace(r'\tag{',r'\tag{')
 s=re.sub(r'\\\]\n\n(?=% Source PDF \d+\n\\origpage\{\d+\}%\n[a-z])',r'\\]\n',s)
 return final(s)
def save():
 s=common(''.join(pages.values()))
 Path(texfile(c)).write_text(s)
_normal=common
def common(s):
 s=re.sub(r'(?<!\\emph\{)\b(QM|ECM|Fields|Mechanics|PK)(?=,? \(\d)',r'\\emph{\1}',s)
 s=re.sub(r'(?<![A-Za-z\\])i(?=e_|f_|m\\phi|\\xi|\\rho|\\sqrt|\^l|\\lambda|\(-1\)|\(\\rho)',r'\\ii ',s)
 s=s.replace(r'\frac{i}{',r'\frac{\ii}{').replace(r'e^{\pm \ii',r'\e^{\pm \ii')
 return _normal(s)
