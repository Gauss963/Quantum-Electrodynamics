from pathlib import Path
import re
q=Path('tmp/pdfs/layer')
def read(n):return (q/f'{n:03}.txt').read_text()
a=[]
for n,b,title,pars,sign in [
 (3,1,'Preface to the Second Edition',['As well as','A word','We have, alas','Our sincere'],r'''\medskip
\noindent\emph{July 1979}\hfill\begin{tabular}[t]{@{}r@{}}
\textsc{E. M. Lifshitz}\\
\textsc{L. P. Pitaevski\u{\i}}
\end{tabular}\par'''),
 (5,2,'From the Preface to the First Edition',['This branch','In the choice','In the discussion','The discussion','This book has','Our thanks'],r'''\medskip
\noindent\emph{June 1967}\hfill\textsc{V. B. Berestetski\u{\i}, E. M. Lifshitz, L. P. Pitaevski\u{\i}}\par''')]:
 s=' '.join(l.strip() for l in read(n).splitlines()[b:-(3 if n==3 else 2)]).replace('¬ ','').replace('Berestets- kii,who',r'Berestetski\u{\i}, who').replace('“',chr(96)*2).replace('”',"''").replace('’',"'").replace('matrix vector previously',r'matrix vector $\gamma^\mu$, previously').replace('Krainov',r'Kra\u{\i}nov').replace('Baler',r'Ba\u{\i}er').replace('B. E. Meierovich',r"B. \'E. Me\u{\i}erovich").replace('§',r'\S{}').replace('1959-60','1959--60').replace('electron-positron','electron--positron')
 s=s.replace('Course of Theoretical Physics',r'\emph{Course of Theoretical Physics}').replace('the Course.',r'the \emph{Course}.')
 for k in pars:s=s.replace(' '+k,'\n\n'+k)
 s=s.replace('The first edition',r'\lead{The} first edition').replace('In accordance',r'\lead{In accordance}').replace('the Course ',r'the \emph{Course} ')
 a.extend(['% Source PDF '+str(n),r'\frontchapter{'+title+'}',s,'',sign,''])
Path('preface.tex').write_text('\n'.join(a))
sections=[]
for n in range(7,11):
 for line in read(n).splitlines():
  if line.startswith('§'):
   number,title,page=re.fullmatch('§(\\d+)\\. (.*) (\\d+)',line.strip()).groups()
   assert int(number)==len(sections)+1
   sections.append(f"{int(page)+14} §{number}. "+title.replace('’',"'"))
assert len(sections)==144
Path('tmp/pdfs/sections').write_text('\n'.join(sections)+'\n')
