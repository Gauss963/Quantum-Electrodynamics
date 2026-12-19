import re
from pathlib import Path
p=Path('tools/chapter.py')
p.write_text(p.read_text().replace('import subprocess','import re\nimport subprocess').replace(r"before.count(r'\section{')",r"len(re.findall(r'^\\section(?:\[|\{)', before, re.M))"))
p=Path('diagram-styles.tex')
p.write_text(p.read_text().replace(r'\hbox{\input{figures/#1}}',r'\hbox{\hypertarget{graph.#1}{}\input{figures/#1}}'))
special={2:[520],3:[148,174,281,638,654,962,408,412],4:[132],5:[206,685,704,1151],10:[721,838],11:[45,198,224,362,433,535,558,569,716],12:[103,178,199,203,207,309,310,330,453,457,463,471,476,690,691,716,1083,1132,1151,1187,1738],14:[75]}
for c in range(1,15):
 p=Path(f'chapter{c}.tex')
 out=[]
 for j,l in enumerate(p.read_text().splitlines(keepends=True),1):
  l=l.replace(r'_{\ii 0}',r'_{i0}').replace(r'_\ii  ',r'_i ')
  l=re.sub(r'(?<![\\a-zA-Z_])i(?=\\(?!rangle)|e|\[|\(|[A-Z])',r'\\ii ',l)
  l=re.sub(r'(\\e\^\{-?)i(?=[xs|])',r'\1\\ii ',l)
  if j in special.get(c,[]):
   l=re.sub(r'(?<![\\a-zA-Z_^])i(?=[\s}\)\]\$\|,+-]|(?:m|x|q)(?![a-z]))',lambda m:r'\ii'+(' ' if l[m.end()].isalpha() else ''),l)
  if c==8 and r'\tag{73.13}' in l:
   out.append(r'\begingroup\setlength{\abovedisplayskip}{6pt plus 2pt minus 2pt}'+'\n')
   l+=r'\endgroup'+'\n'
  out.append(l)
 if ''.join(out)!=p.read_text():p.write_text(''.join(out))
p=Path('figures/fig009.tex')
s=p.read_text()
i=s.rfind('(-.15,4.93)')
assert i>0
p.write_text(s[:i]+s[i:].replace('(-.15,4.93)','(.04,4.85)'))
