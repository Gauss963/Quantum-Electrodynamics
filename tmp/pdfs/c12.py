from graph import *

_save=save
def save():
 for n in pages:
  page(n,lambda t:re.sub(r'\\mathcal\{([DPGMAUS])\}',r'\\mathscr{\1}',t).replace(r'\text{polar}',r'\text{polar.}').replace(r'\text{im }',r'\operatorname{im} ').replace(r'\text{re }',r'\operatorname{re} '))
 _save()
def display(n,name,body,opts=''):
 after(n,r'\['+file(name,body,opts)+r'\]')
after(6,graph('113.1',r"""\draw[photon] (2.32,0)--node[below=1pt] {$k$} (.85,0);
\draw[photon] (-.85,0)--node[below=1pt] {$k$} (-2.32,0);
\draw[electron,flow=.78] (.85,0) to[bend right=56] coordinate[midway] (T) (-.85,0);
\draw[electron,flow=.78] (-.85,0) to[bend right=56] coordinate[midway] (B) (.85,0);
\foreach \c in {T,B}\draw[black,thick] (\c) ++(-.07,-.07)--++(.14,.14) (\c) ++(-.07,.07)--++(.14,-.14);
\node[above=2pt] at (T) {$p$};
\node[below=2pt] at (B) {$p-k$};"""))
display(21,'pair113',r"""\draw[photon] (0,1.17)--node[right] {$k$} (0,0);
\draw[fermion] (0,0)--(-.87,-.87) node[below] {$p_-$};
\draw[fermion] (.87,-.87) node[below] {$-p_+$}--(0,0);""")
edit(515,('|p|',r'|\mathbf p|'))
edit(516,(r'j^\mu *',r'j^{\mu *}'))
line(70,lambda t:t.replace('> 4',r'\gg 4'))


edit(520,(r'\int_m',r'\int_{2m}'))
for i in (519,520,521):
 page(i,lambda t:t.replace('e^{iry}',r'\e^{\ii ry}').replace('e^{-',r'\e^{-'))
edit(522,(r'i\varphi',r'\ii\mathcal{P}'))
line(165,r"""\[\begin{array}{llll}
\text{(a)} & p_0=\varepsilon-\ii0, & \text{(a$'$)} & p_0=-\varepsilon+\ii0,\\ """)
line(166,r"""\text{(b)} & p_0=k_0-\varepsilon+\ii0, & \text{(b$'$)} & p_0=k_0+\varepsilon-\ii0.
\end{array}\]""")
edit(524,(r'm^2] - i0}',r'm^2]} - i0'))


edit(529,(r'j_i^\mu *_f',r'j_{if}^{\mu *}'))
line(307,r'\[\begin{aligned}\bar u_2&=\sqrt{2m}\begin{pmatrix} w_2^* & 0\end{pmatrix},\\ u_1&=\sqrt{2m}\begin{pmatrix}w_1\\0\end{pmatrix},\end{aligned}\]')
edit(530,(r'\mathbf{M}',r'M'),(r'w_1^2 \mathbf{0} \sigma',r'w_2^*\bm{\sigma}'),(r'\Sigma',r'\bm{\Sigma}'))
edit(531,(r'w \frac{1}{2}w_1',r'w_2^* w_1'),(r'\Phi_k',r'\Phi_{\mathbf{k}}'),(r'\sigma \cdot \mathbf{H}_k',r'\bm{\sigma}\cdot\mathbf{H}_{\mathbf{k}}'))
after(322,graph('117.1',r"""\draw[photon] (0,2.71)--node[right] {$k$} (0,1.68);
\draw[FieldTeal,densely dotted,thick] (-1.96,.92)--(1.96,.92);
\draw[fermion] (0,1.68)--(-.96,0);
\draw[fermion] (-.96,0)--(-1.56,-1.05) node[below] {$p_-$};
\draw[fermion] (1.56,-1.05) node[below] {$-p_+$}--(.96,0);
\draw[fermion] (.96,0)--(0,1.68);
\node[left] at (-.69,.61) {$p$};
\node[right] at (.69,.61) {$p-k$};
\draw[photon] (-.96,0)--node[below] {$f=p-p_-$} (.96,0);"""))
edit(532,('o_p',r'o_{\mathbf p}'),('o_t',r'o_{\mathbf f}'),(r'+ \\ & \quad +',r'\\ & \quad {}+'))
edit(533,('o_t',r'o_{\mathbf f}'))
edit(534,(r'+ \right. \\ & \left. +',r'\right. \\ & \left. {}+'))


after(408,graph('118.5',r"""\draw[virtual] (0,2.19)--(0,1.4);
\draw[electron] (-1.93,-.53)--(0,1.4)--(1.93,-.53);
\draw[virtual] (-1.4,0)--node[below] {$f$} (-.53,0) (.53,0)--node[below] {$f$} (1.4,0);
\draw[electron] (-.53,0) to[bend left=51] (.53,0) to[bend left=51] (-.53,0);"""))
after(431,'(H. Suura and E. H. Wichmann, 1957; A. Petermann, 1957).')
after(440,graph('119.1',r"""\draw[fermion] (2.09,0)--node[below] {$p$} (.83,0);
\draw[fermion] (.83,0) to[bend right=61] node[above] {$p-k$} (-.83,0);
\draw[photon] (.83,0) to[bend left=61] node[below] {$k$} (-.83,0);
\draw[fermion] (-.83,0)--node[below] {$p$} (-2.09,0);"""))
edit(538,(r'\dots \gamma^\mu',r'\dots \gamma_\mu'),('$M$',r'$\mathcal M$'))
for i in (538,539,540):
 page(i,lambda t:t.replace(r'\bar{M}',r'\bar{\mathcal{M}}').replace('$M(p)',r'$\mathcal{M}(p)').replace(r'- \right. \\ & \left. -',r'\right. \\ & \left. {}-').replace(r'$\mathcal M$',r'$\mathcal{M}$'))
for i in (541,542,543):
 page(i,lambda t:re.sub(r'([Dd])\^\{\([01i]\)\}',r'\1^{(l)}',t))


edit(546,('_{max}',r'_{\max}'),('o_k',r'o_{\mathbf{k}}'),(r'(1-x)]^2} \\',r'(1-x)]^2\mathbf{k}^2} \\'))
edit(547,(r'- \\ &\quad -',r'\\ &\quad {}-'))
edit(550,(r'/|\mathbf{q}^2|',r'/\mathbf{q}^2'),(r'\gamma \cdot',r'\bm{\gamma} \cdot'))
born=r"""\draw[photon] (0,1.02)--node[right=2pt] {$q$} (0,0);
\draw[fermion] (.92,-.89) node[below] {$p$}--(0,0);
\draw[fermion] (0,0)--(-.92,-.89) node[below] {$p'$};"""
after(628,graph('121.1',born+r"""
\node at (0,-1.75) {$M^{(1)}$};
\begin{scope}[shift={(5.12,0)}]
\draw[photon] (-1,1.02)--node[left=2pt] {$q_2=p'-f$} (-1,0);
\draw[photon] (1,1.02)--node[right=2pt] {$q_1=f-p$} (1,0);
\draw[fermion] (1,0)--node[below=1pt] {$f$} (-1,0);
\draw[fermion] (1.92,-.89) node[below] {$p$}--(1,0);
\draw[fermion] (-1,0)--(-1.92,-.89) node[below] {$p'=p+q$};
\node at (0,-1.75) {$M^{(2)}$};
\end{scope}"""))
after(634,graph('121.2',born+r"""
\draw[fermion] (0,2.17) to[bend right=56] (0,1.02);
\draw[fermion] (0,1.02) to[bend right=56] (0,2.17);
\draw[photon] (0,3.16)--node[right=2pt] {$q$} (0,2.17);
\node at (0,-1.52) {(a)};
\begin{scope}[shift={(4.27,0)}]
\draw[photon] (0,3.16)--node[right=2pt] {$q$} (0,2.17);
\draw[fermion] (1.8,-.89) node[below] {$p$}--(1.35,-.125);
\draw[fermion] (1.35,-.125)--(0,2.17);
\draw[fermion] (0,2.17)--(-1.35,-.125);
\draw[fermion] (-1.35,-.125)--(-1.8,-.89) node[below] {$p'$};
\draw[photon] (1.35,-.125)--node[below=2pt] {$k$} (-1.35,-.125);
\node at (0,-1.52) {(b)};
\end{scope}
\draw[decorate,decoration={brace,amplitude=5pt}] (4.27,-1.78)--node[below=5pt] {$M^{(3)}$} (0,-1.78);"""))


edit(551,(r'\bm{\gamma}^0',r'\gamma^0'),(r'\|','|'),(r'+ \\ &\quad +',r'\\ &\quad {}+'))
for n in (696,698,728):
 line(n,lambda t:t.replace(r"\xi'",r"\bm{\zeta}'").replace(r'\mathbf{v} ',r'\bm{\nu} ').replace(r'\mathbf{v}.',r'\bm{\nu}.').replace(r'\nu\tag',r'\bm{\nu}\tag'))
line(719,r"""\[\begin{aligned}
 \int_{1-\delta_1}^1\cdots\dd x
 &=-\frac{1}{1-b}\int_0^{\delta_1}\frac{\dd x'}{[x'^2-(\delta^2/\mathbf p^2)-\ii0]^{1/2}}\\
 &=-\frac{1}{1-b}\left[\int_{\delta/|\mathbf p|}^{\delta_1}
 \frac{\dd x'}{[x'^2-(\delta^2/\mathbf p^2)]^{1/2}}
 +\ii\int_0^{\delta/|\mathbf p|}\frac{\dd x'}{[(\delta^2/\mathbf p^2)-x'^2]^{1/2}}\right]\\
 &=-\frac{1}{1-b}\left[\log\frac{2|\mathbf p|\delta_1}{\delta}+\frac{1}{2}\ii\pi\right].
\end{aligned}\]""")


edit(556,(r'\gamma \cdot',r'\bm{\gamma} \cdot'))
after(815,graph('123.2',r"""\draw[virtual] (-1,1)--(-1,0) (1,1)--(1,0)
 (-1.4,-.71)--node[below] {$k$} (1.4,-.71);
\draw[fermion] (1,0)--node[above] {$f$} (-1,0);
\draw[fermion] (-1,0)--(-1.4,-.71);
\draw[fermion] (-1.4,-.71)--(-1.8,-1.42) node[left] {$p'$};
\draw[fermion] (1.8,-1.42) node[right] {$p$}--(1.4,-.71);
\draw[fermion] (1.4,-.71)--(1,0);"""))
for i in (559,560,561):
 page(i,lambda t:t.replace('E_s^{(1)}',r'E_s^{(\mathrm I)}').replace('E_s^{(I)}',r'E_s^{(\mathrm I)}').replace('E_s^{(II)}',r'E_s^{(\mathrm{II})}'))
edit(561,(r'\mathbf{i}',r'\mathbf{l}'),(r'\mathbf{1}',r'\mathbf{l}'),(r'\hat{p}',r'\hat{\mathbf{p}}'),(r'\gamma',r'\bm{\gamma}'),(r'\sigma',r'\bm{\sigma}'))
edit(562,('_{ss}',"_{ss'}"),(r'\sum_s',r"\sum_{s'}"))
for i in (894,895,896,897):
 line(i,lambda t:t.replace(r'\hat{\mathbf{p}}',r'\dot{\hat{\mathbf{p}}}' if i==896 else r'\dot{\mathbf{p}}'))
edit(563,(r'\sum_s',r"\sum_{s'}"),(r'+ \\ &\quad +',r'\\ &\quad {}+'))
page(564,lambda t:t[:t.index('\n$n$\n')]+r"""
\begin{center}
\begin{tabular*}{.83\linewidth}{@{\extracolsep{\fill}}lccccc@{}}
\toprule
$n$ & $1$ & $2$ & $3$ & $4$ & $\infty$\\
\midrule
$L_{n0}$ & $-2.984$ & $-2.812$ & $-2.768$ & $-2.750$ & $-2.721$\\
\bottomrule
\end{tabular*}
\end{center}
"""+t[t.index('The unperturbed levels'):])


after(987,graph('125.2',r"""\exchangegraph{p'_-}{p_-}{-p_+}{-p'_+}{p_--p'_-}
\node at (0,-1.56) {(a)};
\begin{scope}[shift={(5.4,0)}]
\exchangegraph{-p_+}{p_-}{p'_-}{-p'_+}{p_-+p_+}
\node at (0,-1.56) {(b)};
\end{scope}"""))
line(990,lambda t:t.replace('_{ll}', '_{il}').replace(r'\gamma_{lm}',r'\gamma_{im}'))
line(994,lambda t:graph('125.4',r"""\foreach \x in {-4.72,4.72}{
 \begin{scope}[shift={(\x,0)}]
 \draw[fermion] (1.29,1.28) node[right] {$p_-$}--(.64,.58);
 \draw[fermion] (-.64,.58)--(-1.29,1.28) node[left] {$p'_-$};
 \draw[fermion] (.64,.58)--(-.64,.58);
 \end{scope}}
\begin{scope}[shift={(-4.72,0)}]
\node at (0,.87) {$q$};
\draw[photon] (-.64,-.58)--node[left=2pt] {$q-p'_-$} (-.64,.58);
\draw[photon] (.64,.58)--node[right=2pt] {$p_--q$} (.64,-.58);
\draw[fermion] (-.64,-.58)--node[below=7pt,font=\scriptsize] {$q-p_+-p_-$} (.64,-.58);
\draw[fermion] (-1.29,-1.28) node[left] {$-p'_+$}--(-.64,-.58);
\draw[fermion] (.64,-.58)--(1.29,-1.28) node[right] {$-p_+$};
\end{scope}
\draw[fermion] (1.06,1.78) node[right] {$p_-$}--(0,1.16);
\draw[fermion] (0,1.16)--(-1.06,1.78) node[left] {$-p_+$};
\draw[fermion] (1.06,-1.78) node[right] {$-p'_+$}--(0,-1.16);
\draw[fermion] (0,-1.16)--(-1.06,-1.78) node[left] {$p'_-$};
\draw[virtual] (0,1.16)--(0,.53) (0,-.53)--(0,-1.16);
\draw[fermion] (0,.53) to[bend right=60] (0,-.53);
\draw[fermion] (0,-.53) to[bend right=60] (0,.53);
\begin{scope}[shift={(4.72,0)}]
\draw[virtual] (-.64,-.58)--(-.64,.58) (.64,.58)--(.64,-.58);
\draw[fermion] (.64,-.58)--(-.64,-.58);
\draw[fermion] (-.64,-.58)--(-1.29,-1.28) node[left] {$-p_+$};
\draw[fermion] (1.29,-1.28) node[right] {$-p'_+$}--(.64,-.58);
\end{scope}
\foreach \x/\l in {-4.72/a,0/b,4.72/c}\node at (\x,-2.13) {(\l)};
\foreach \x/\s/\l in {-2.48/1/d,2.48/-1/e}{
 \begin{scope}[shift={(\x,-4.21)}]
 \draw[virtual] (0,.59)--(0,-.59) (-.86,\s*1.09)--(.86,\s*1.09);
 \foreach \t/\a/\b in {1/{p'_-}/{p_-},-1/{-p_+}/{-p'_+}}{
 \ifdim\t pt=\s pt
  \draw[fermion] (1.548,\t*1.49) node[right] {$\b$}--(.86,\t*1.09);
  \draw[fermion] (.86,\t*1.09)--(0,\t*.59);
  \draw[fermion] (0,\t*.59)--(-.86,\t*1.09);
  \draw[fermion] (-.86,\t*1.09)--(-1.548,\t*1.49) node[left] {$\a$};
 \else
  \draw[fermion] (1.548,\t*1.49) node[right] {$\b$}--(0,\t*.59);
  \draw[fermion] (0,\t*.59)--(-1.548,\t*1.49) node[left] {$\a$};
 \fi}
 \node at (0,-1.79) {(\l)};
 \end{scope}}""",r'scale=.91,font=\footnotesize')+'\n'+t)
edit(568,('(4q)','(4a)'))
edit(569,(r'\gamma \cdot',r'\bm{\gamma} \cdot'),('(q - p_-)^2',"(q - p'_-)^2"))


def ladder(xs,count,shade=False,labels=False,show=False,q=False):
 last=(count-1)*1.62
 out=[r'\begin{scope}[shift={('+str(xs)+r',0)}]']
 for k in range(count-1):
  for b in ['left','right']:
   out.append(r'\draw[electron,line width=1.42pt] ('+str(k*1.62)+',0) to[bend '+b+'=60] ('+str(k*1.62+1.62)+',0);')
 if q:
  out.append(r"""\node[above] at (.81,.47) {$q$};
\node[below] at (.81,-.47) {$q-p'_+-p'_-$};""")
 for y in (1,-1):
  for s in (1,-1):
   p={(1,1):'p_-',(-1,1):"p'_-",(1,-1):'-p_+',(-1,-1):"p'_+" if q else "-p'_+"}[s,y]
   x=last if s>0 else 0
   a='('+str(x)+',0)'
   b='('+str(x+s*.78)+','+str(y*.8)+')'
   if labels:b+=r' node['+('right' if s>0 else 'left')+'] {$'+p+'$}'
   out.append(r'\draw[electron,flow=' + ('.82] '+a+'--'+b if s*y<0 else '.41] '+b+'--'+a)+';')
 for k in range(count):
  style='proper,preaction={fill=white}' if shade and k==count-1 else 'blob'
  pos='('+str(k*1.62)+',0)'
  out.append(r'\node['+style+r',minimum size=7.8mm] at '+pos+' {};')
  if show:out.append(r'\node[fill=white,inner sep=.3pt,circle] at '+pos+r' {$\ii'+(r'\Gamma' if style.startswith('proper') else r'\tilde\Gamma')+'$};')
 return '\n'.join(out+[r'\end{scope}'])
def chain(*parts):
 return '\n'.join(r'\node at ('+str(v[0])+',0) {$'+v[1]+'$};' if isinstance(v,tuple) else v for v in parts)
after(1015,graph('125.9',chain(ladder(0,1,True,True,True),(1.78,'='),ladder(3.06,1,show=True),(4.41,'+'),ladder(5.72,2,show=True),(8.68,'+'),ladder(9.99,3,show=True),(14.67,r'+\dots')),r'scale=.801,font=\scriptsize'))
display(1020,'ladder125',chain(ladder(0,2,True),(2.91,'='),ladder(4.21,2),(7.13,'+'),ladder(8.44,3),(13.08,r'+\dots')),r'scale=.88')
after(1022,graph('125.10',chain(ladder(0,2,True,True,q=True),(3.78,'='),ladder(6,1,True,True),(8.31,'-'),ladder(10.55,1,False,True)),r'scale=.92,font=\footnotesize'))
line(1025,lambda t:t.replace(r'\[i',r'\[\begin{aligned} &\ii ').replace(' = i',r' = \ii ').replace(r' + \int',r'\\ &\quad{}+ \int').replace(r'\times \times',r'\\ &\qquad{}\times').replace(r'\tag',r'\end{aligned}\tag'))
line(1029,lambda t:align(t.replace(r'\times \times',r'\times'),r' \times '))
line(1037,lambda t:t.replace(r'\[i',r'\[\begin{aligned} &\ii ').replace(' = ',r' \\ &\quad = ').replace(r'\tag',r'\end{aligned}\tag'))


line(1047,lambda t:t.replace('aligned','gathered'))
after(1083,graph('126.1',r"""\foreach \x/\label/\leftleg/\rightleg/\horiz/\vert in {0/a/virtual/virtual/electron/electron,3.8/b/virtual/electron/electron/virtual,7.6/c/electron/electron/virtual/electron}{
 \begin{scope}[shift={(\x,0)}]
 \draw[\horiz] (-.58,.58)--(.58,.58) (-.58,-.58)--(.58,-.58);
 \draw[electron] (-.58,.58)--(-.58,-.58);
 \draw[\vert] (.58,.58)--(.58,-.58);
 \foreach \s in {-1,1}{
 \draw[\leftleg] (-1.32,\s*1.32)--(-.58,\s*.58);
 \draw[\rightleg] (1.32,\s*1.32)--(.58,\s*.58);}
 \node at (0,-1.48) {(\label)};
 \end{scope}}"""))
box=r"""\draw[fermion] (.84,.84)--node[above=1pt] {$q$} (-.84,.84);
\draw[fermion] (-.84,.84)--node[left=2pt] {$q-k_4$} (-.84,-.84);
\draw[fermion] (-.84,-.84)--node[below=1pt] {$q-k_1-k_2$} (.84,-.84);
\draw[fermion] (.84,-.84)--node[right=2pt] {$q-k_2$} (.84,.84);
\draw[photon] (-.84,.84)--(-1.84,1.84) node[above] {$k_4=k_1+k_2-k_3$};
\draw[photon] (1.84,1.84) node[right] {$k_2$}--(.84,.84);
\draw[photon] (1.84,-1.84) node[right] {$k_1$}--(.84,-.84);
\draw[photon] (-.84,-.84)--(-1.84,-1.84) node[left] {$k_3$};"""
after(1089,graph('126.2',box))
line(1099,lambda t:t.replace(r'\[M',r'\[\left.\begin{gathered} M').replace(r' \left. \right\} ',r' \\ ').replace(r'\tag',r'\end{gathered}\right\}\tag'))
display(1108,'channel126',r"""\draw[fermion] (1.48,0) to[bend right=47] node[above] {$q$} (-1.48,0);
\draw[fermion] (-1.48,0) to[bend right=47] node[below] {$q-k_1-k_2$} (1.48,0);
\foreach \y/\l/\r in {1/4/2,-1/3/1}{
 \draw[electron,flow=.82] (-1.48,0)--(-2.5,\y) node[left] {$k_\l$};
 \draw[electron,flow=.42] (2.5,\y) node[right] {$k_\r$}--(1.48,0);}
\foreach \x in {-1.48,1.48}\node[blob] at (\x,0) {};""")


display(1115,'crossed126',r"""\draw[fermion] (1.48,0) to[bend right=47] node[above] {$q-k_4$} (-1.48,0);
\draw[fermion] (-1.48,0) to[bend right=47] node[below] {$q-k_2$} (1.48,0);
\draw[electron,flow=.82] (-1.48,0)--(-2.5,1) node[left] {$k_3$};
\draw[electron,flow=.42] (-2.5,-1) node[left] {$k_1$}--(-1.48,0);
\draw[electron,flow=.42] (2.5,1) node[right] {$k_2$}--(1.48,0);
\draw[electron,flow=.82] (1.48,0)--(2.5,-1) node[right] {$k_4$};
\foreach \x in {-1.48,1.48}\node[blob] at (\x,0) {};""")
edit(577,(r'\sqrt{(s+t)\sqrt{(-t)}}',r'\sqrt{s+t}\sqrt{-t}'))
line(1137,lambda t:t.replace('aligned','gathered').replace('&','').replace(',  t',r',\qquad t'))


line(1203,lambda t:t.replace(r' +\]',r'\]'))
def square(x,name,labels):
 b=box.replace('=k_1+k_2-k_3','').replace('node[above] {$k_4$}', 'node[left] {$k_4$}')
 if x:
  b=re.sub(r'node\[[^]]+\] \{\$q[^}]+\}', '', b).split(r'\draw[photon]')[0]
  for (s,t),i in zip([(-1,1),(1,1),(-1,-1),(1,-1)],labels):
   a=f'({s*.84},{t*.84})'
   z=f'({s*1.84},{t*1.84}) node['+('left' if s<0 else 'right')+'] {$k_'+i+'$}'
   b+=r'\draw[photon] '+(a+'--'+z if int(i)>2 else z+'--'+a)+';\n'
 return r'\begin{scope}[shift={('+str(x)+',0)}]\n'+b+r'\node at (0,-2.12) {('+name+r')};\end{scope}'
after(1214,graph('127.1',square(0,'a','')+square(5.57,'b','2431')+square(11.14,'c','3241'),r'scale=.743,font=\footnotesize'))
edit(580,(r'e_3^\nu e_4^\rho',r'e_3^{\nu *} e_4^{\rho *}'))
edit(581,(r'\mp \lambda_2',r'-\lambda_2'))
line(1258,r'\[M_{++++},\quad M_{++--},\quad M_{+-+-},\quad M_{+--+},\quad M_{+++-}\]')
line(1262,r'\[|M_{fi}|^2 \rightarrow \tfrac14 \{ 2|M_{++++}|^2 + 2|M_{++--}|^2 + 2|M_{+-+-}|^2 + 2|M_{+--+}|^2 + 8|M_{+++-}|^2 \}.\tag{127.13}\]')
line(1266,lambda t:t.replace('+---','+-+-',1).replace('+---','+--+'))
edit(582,('and $M_{++--}$ are','and $M_{+++-}$ are'))

edit(583,('M_{+++}$, $M_{++-}$ and $M_{++--}','M_{++++}$, $M_{++--}$ and $M_{+++-}'))
line(1298,lambda t:t.replace(r'\quad (127.18) \end{aligned}',r'\end{aligned}\tag{127.18}').replace(r'- \\',r'\\').replace(r'+ \\',r'\\'))
line(1299,lambda t:t.replace('++--','+++-').replace(r'- \\',r'\\'))
edit(584,(r'\sqrt{-s - 1}',r'\sqrt{-s} - 1'))
edit(585,('+---+','+--+'),('+---','+-+-'))
edit(586,(r'\dd \omega, \quad \theta',r'\dd o, \quad \theta'),(r'\hat{E}',r'\hat{\mathbf E}'),(r'\hat{H}',r'\hat{\mathbf H}'))

edit(587,*[(r'\hat{'+x+'}',r'\hat{\mathbf '+x+'}') for x in 'EHA'],(r'\ii \mathbf{k}x',r'\ii kx'),(r'-i \langle',r'-\ii \langle'),('= i(2',r'= \ii (2'))
edit(589,(r'\theta \ll m/\omega',r'\theta \lesssim m/\omega'))
edit(591,(r'\mathcal{E}_0^{(-)}',r'\varepsilon_{\mathbf p\sigma}^{(-)}'))
for n in (592,593,594):
 edit(n,(r'\varepsilon_p^{(-)}',r'\varepsilon_{\mathbf p}^{(-)}'))
 page(n,lambda t:t.replace('e^{-',r'\e^{-').replace('iE',r'\ii E'))


for n in (595,596):
 page(n,lambda t:t.replace(r'\mathcal{F}',r'\mathscr{F}').replace(r'i\mathcal',r'\ii \mathcal').replace('i|e|',r'\ii |e|').replace('e^{-',r'\e^{-').replace('e^{3',r'\e^{3'))
for tag,aa,bb in [('17',"L'","a"),('18','a','b')]:
 edit(595,(r'\['+aa+' = '+(r'\frac{m^4}' if tag=='17' else r'-\frac{\ii'),r'\[\left.\begin{gathered} '+aa+' = '+(r'\frac{m^4}' if tag=='17' else r'-\frac{\ii')),(r'\tag{129.'+tag+r'}\]'+'\n'+r'\['+bb+' = ',r'\\ '+bb+' = '))
edit(595,(r'c^3).\]',r'c^3).\end{gathered}\right\}\tag{129.17}\]'),(r'\right\},\]',r'\right\},\end{gathered}\right\}\tag{129.18}\]'))
edit(598,(r'\sqrt{[p^2(z) + m^2] + |e| Ez}',r'\sqrt{p^2(z) + m^2} + |e| Ez'),(r'\int_{z_1}^{z_2}',r'\int_{z_2}^{z_1}'))
edit(600,(r'\mathbf{B}$\textsubscript{0}',r'\mathbf{B}_0$'),('kb-plane',r'$\mathbf{k}\mathbf{b}$-plane'),(r'k\textsubscript{1} and k\textsubscript{2}',r'$\mathbf{k}_1$ and $\mathbf{k}_2$'),("k · D' = 0",r"$\mathbf k\cdot\mathbf{D}'=0$"),("k · E'",r"$\mathbf k\cdot\mathbf E'$"),("b · E'",r"$\mathbf b\cdot\mathbf E'$"))
page(600,lambda t:re.sub(r"\b([BHED])'(?!\$)",lambda m:r'$\mathbf{'+m[1]+"}'$",t))
K=r'\bm{\kappa}'
edit(601,(r'\mathbf{k}k',K+'k'),(r'\mathbf{k} = \mathbf{k}/k',K+r' = \mathbf{k}/k'),(r'n(\mathbf{k})','n('+K+')'),(r'n_1(\mathbf{k})','n_1('+K+')'),(r'n_2(\mathbf{k})','n_2('+K+')'))
edit(602,(r'n(\mathbf{k},','n('+K+','),('e_k^* e_{2l}^*,','e_{1k}^* e_{2l}^*.'))


edit(603,(r'\parallel\perp\parallel',r'\parallel\perp,\parallel'),('B_{cr}',r'B_{\mathrm{cr}}'))
after(1691,graph('130.15',r"""\draw[electron] (-.7,-.52) rectangle (.7,.52);
\draw[photon] (-.7,.52)--(-2.4,.52) node[left] {$k_2$};
\draw[photon] (-.7,-.52)--(-2.4,-.52) node[left] {$k_1$};
\draw[photon] (2.4,-.52) node[right] {$k$}--(.7,-.52);
\draw[virtual] (.7,.52)--(2.4,.52);"""))
after(1700,graph('130.16',r"""\draw[electron] (0:1) \foreach \a in {60,120,...,300}{--(\a:1)}--cycle;
\draw[photon] (120:1)--(-2.45,.866) node[left] {$k_1$};
\draw[photon] (-1,0)--(-2.45,0) node[left] {$k_2$};
\draw[photon] (2.45,.866) node[right] {$k$}--(60:1);
\draw[virtual] (1,0)--(2.45,0) (240:1)--(-2.45,-.866) (300:1)--(2.45,-.866);"""))
edit(604,(r'\mathcal{F}',r'\mathscr{F}'))
edit(605,('-i(2',r'-\ii (2'))
edit(606,('B_{cr}',r'B_{\mathrm{cr}}'))


edit(608,('path C in','path $C$ in'),("path C')","path $C'$)"),("ik'",r"\ii k'"),('id^4',r'\ii \dd^4'))

save()
