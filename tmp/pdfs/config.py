from pathlib import Path
import re,json,fitz
root=Path('tmp/pdfs')
source='cover/Quantum Electrodynamics.pdf'
starts=[15,19,47,76,132,173,235,261,297,331,368,470,515,611,638,662]
titles='Introduction|Photons|Bosons|Fermions|Particles in an External Field|Radiation|Scattering of Radiation|The Scattering Matrix|Invariant Perturbation Theory|Interaction of Electrons|Interaction of Electrons with Photons|Exact Propagators and Vertex Parts|Radiative Corrections|Asymptotic Formulae of Quantum Electrodynamics|Electrodynamics of Hadrons'.split('|')
def texfile(i):return f'chapter{i}.tex' if i else 'introduction.tex'
sp=[];sections=[]
for l in (root/'sections').read_text().splitlines():
 p,n,t=re.match(r'(\d+) §(\d+)\. (.*)',l).groups()
 sp.append(int(p));sections.append(t)
figpages=[200,216,216,217,274,275,275,276,276,277,278,279,372,389,397,398,408,432,517,519,523,524,578,586,608]
if __name__=='__main__':
 d=fitz.open(source)
 lines=[[[*line['bbox'],''.join(s['text'] for s in line['spans'])] for block in p.get_text('dict',flags=0)['blocks'] for line in block.get('lines',[])] for p in d]
 (root/'lines.json').write_text(json.dumps(lines,ensure_ascii=False))
def final(s):
 s=re.sub(r"('+)(_(?:\{[^{}]+\}|[a-zA-Z0-9]))(?= *\^)",r'\2\1',s)
 s=re.sub(r"(\\mathcal\{E\}|[pv])_(\d)'_\{(\\m(?:ax|in))\}",r"\1'_{\2\,\3}",s)
 s=re.sub(r'\\(?:text|mathrm|operatorname)\{(\\nabla[^{}]*)\}',r'\1 ',s)
 return s
_clean=final
def final(s):
 s=_clean(s)
 s=re.sub(r"('+)\s*\^(\{[^{}]+\}|\\[A-Za-z]+|[0-9A-Za-z*])",lambda m:"^{"+(r"\prime "*len(m[1]))+m[2].strip('{}')+"}",s)
 s=re.sub(r'(?<![a-zA-Z\\])d\s*(?=\\(?:cos|sin|ln|Gamma|mathscr|Phi|Delta|Theta|Pi|Sigma|bm|varepsilon|ell|bar|dot|hat)(?![A-Za-z]))',r'\\dd ',s)
 return s
def movenote(t,anchor,key):
 off=t.index('\\fn{'+key);start=off+3
 level=0
 for i in range(start,len(t)):
  level+=(t[i]=='{')-(t[i]=='}')
  if not level:break
 note=t[off:i+1]
 return (t[:off]+t[i+1:]).replace(anchor,anchor+note,1)
_base=final
def final(s):
 h={'THE BORN CASE':'The Born case','LONDON CASE':'London case','PIPPARD CASE':'Pippard case'}
 s=re.sub(r'^(?:[A-Z -]{5,})$',lambda m:r'\subsection*{'+h.get(m[0],m[0].capitalize())+'}',s,flags=re.M)
 s=re.sub(r'\\S\{\}\\S\{\}(\d+)-(?=\d)',r'\\S{}\\S{}\1--',s)
 return _base(s)
