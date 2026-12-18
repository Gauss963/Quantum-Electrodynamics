from base import *
def file(name,body,opts=''):
 if not body.startswith('%'):
  body=r'\begin{tikzpicture}[qed'+(','+opts if opts else '')+']\n'+body.strip()+'\n'+r'\end{tikzpicture}'
 Path('figures',name+'.tex').write_text(body.strip()+'\n')
 return r'\qedgraph{'+name+'}'
def graph(name,body,opts='',prefix='',suffix=''):
 return r'\['+prefix+file('eq'+name.replace('.','-'),body,opts)+suffix+r'\tag{'+name+r'}\]'
def after(n,expr):
 line(n,lambda l:l+'\n'+expr)
def extend(n,expr):
 i=int(raw.splitlines()[0].split()[-1])+sum(a.startswith('% Source PDF') for a in raw.splitlines()[1:n])
 anchor=raw.splitlines()[n-1]
 if anchor not in pages[i]:raise Exception(n)
 after(n,expr)
def align(t,cut,split=' = '):
 return t.replace(r'\[',r'\[\begin{aligned}').replace(split,' &'+split.strip()+' ',1).replace(cut,r' \\ &\quad {}'+cut.strip()+' ',1).replace(r'\tag',r'\end{aligned}\tag')
def gather(t):
 return t.replace(r'\[',r'\[\begin{gathered}').replace(r'\tag',r'\end{gathered}\tag') if r'\tag' in t else t.replace(r'\[',r'\[\begin{gathered}').replace(r'\]',r'\end{gathered}\]')
