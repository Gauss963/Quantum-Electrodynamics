from graph import *

_save=save
def save():
 for n in pages:
  page(n,lambda t:re.sub(r'\\mathcal\{([DPGMAUS])\}',r'\\mathscr{\1}',t).replace(r'= i \cdot',r'= \ii \cdot').replace(r'\alpha i \int',r'\alpha \ii \int'))
 _save()
def display(n,name,body,opts=''):
 after(n,r'\['+file(name,body,opts)+r'\]')
line(6,lambda t:t.replace('|k|','|k^2|'))
line(11,lambda t:t.replace(r'\ll',r'\lesssim'))
edit(612,('we, have','we have'),(r'D^{(1)}',r'D^{(l)}'),(r' + \\ &\quad +',r' \\ &\quad +'))
def triangle(second=False):
 a=r"""\draw[photon] (0,1.05)--node[right=2pt] {$k=0$} (0,0);
\draw[fermion] (0,0)--node[left=3pt] {$p_1$} (-.8,-1.16);
\draw[fermion] (.8,-1.16)--node[right=3pt] {$p_1$} (0,0);
\draw[photon] (.8,-1.16)--node[below=2pt] {$p-p_1$} (-.8,-1.16);"""
 x,y=.8,-1.16
 if second:
  a=a.replace('$p-p_1','$p_2-p_1')+r"""
\draw[fermion] (-.8,-1.16)--node[left=3pt] {$p_2$} (-1.6,-2.32);
\draw[fermion] (1.6,-2.32)--node[right=3pt] {$p_2$} (.8,-1.16);
\draw[photon] (1.6,-2.32)--node[below=2pt] {$p-p_2$} (-1.6,-2.32);"""
  x,y=1.6,-2.32
 return a+rf"""
\draw[fermion] ({-x},{y})--node[left=3pt] {{$p$}} ({-x-.6},{y-.87});
\draw[fermion] ({x+.6},{y-.87})--node[right=3pt] {{$p$}} ({x},{y});"""
display(37,'vertex132a',triangle())
display(54,'vertex132b',triangle(True))
line(57,lambda t:align(t,r" \times ").replace(r"\]",r"\end{aligned}\]"))
stem=r"""\draw[virtual] (0,.95)--(0,0);
\node[vertex] at (0,0) {};
\foreach \s in {-1,1}{\draw[electron,line width=1.7pt] (0,0)--(\s*.72,-1.2) node[vertex] {};"""
line(64,graph('132.12',stem+r"""
\draw[electron] (\s*.72,-1.2)--(\s*1.14,-1.9);}
\draw[virtual,line width=1.5pt] (-.72,-1.2)--(.72,-1.2);"""))
line(68,graph('132.13',stem+r"""
\draw[electron,line width=1.7pt] (\s*.72,-1.2)--(\s*1.2,-2) node[vertex] {};
\draw[electron] (\s*1.2,-2)--(\s*1.6,-2.67);
\draw[virtual,line width=1.5pt] (\s*.72,-1.2)--(-\s*1.2,-2);}"""))


edit(616,(r'\log(e^2/m^2)',r'\log(\varepsilon^2/m^2)'),(r'when $e \sim 10',r'when $\varepsilon \sim 10'))
edit(617,(r'\dd (\alpha_c',r'd(\alpha_c'))
edit(621,(r'are $\ll m^2',r'are $\lesssim m^2'))
after(167,graph('134.9',r"""\foreach \y/\a/\b in {.7/3/1,-.7/4/2}{
 \draw[fermion] (3,\y) node[right] {$p_\b$}--(1,\y);
 \draw[fermion] (-1,\y)--(-3,\y) node[left] {$p_\a$};}
\draw[fermion] (1,.7)--node[above=2pt] {$p_1+q$} (-1,.7);
\draw[fermion] (1,-.7)--node[below=2pt] {$p_2-q$} (-1,-.7);
\draw[photon] (-1,-.7)--node[left=2pt] {$p_3-p_1-q$} (-1,.7);
\draw[photon] (1,-.7)--node[right=2pt] {$q$} (1,.7);"""))
after(177,graph('134.10',r"""\draw[fermion] (2,.74) node[right] {$p_1$}--(0,.74);
\draw[fermion] (0,.74)--node[right=2pt] {$p_1-p_4$} (0,-.74);
\draw[fermion] (0,-.74)--(-2,-.74) node[left] {$p_3$};
\draw[photon] (0,.74)--(-2,.74) node[left] {$p_4$};
\draw[photon] (2,-.74) node[right] {$p_2$}--(0,-.74);"""))
lower=r"""\draw[virtual] (-.67,-.57)--(-.67,.57) (.67,-.57)--(.67,.57);
\draw[electron] (-.67,-.57) rectangle (.67,-1.46);
\draw[photon] (2.1,-1.46) node[right] {$p_2$}--(.67,-1.46);
\draw[photon] (-.67,-1.46)--(-2.1,-1.46) node[left] {$p_4$};"""
after(184,graph('134.11',lower+r"""
\draw[fermion] (2.1,.57) node[right] {$p_1$}--(.67,.57);
\draw[fermion] (.67,.57)--(-.67,.57);
\draw[fermion] (-.67,.57)--(-2.1,.57) node[left] {$p_3$};"""))
line(197,graph('134.13',re.sub(r' node\[\w+\] \{[^}]+\}', '', lower)+r"""
\draw[electron] (-.67,.57) rectangle (.67,1.46);
\draw[photon] (2.1,1.46)--(.67,1.46);
\draw[photon] (-.67,1.46)--(-2.1,1.46);"""))
line(222,lambda t:t.replace(r'are $\sim',r'are\[\sim').replace('1$ and',r'1\]and'))


after(226,graph('135.4',triangle().replace('k=0','q').replace('p-p_1','f').replace('$p_1$','$p_2-f$',1).replace('$p_1$','$p_1-f$').replace('$p$','$p_2$',1).replace('$p$','$p_1$')))
edit(626,('from -1 to','from $-1$ to'))
edit(628,(r'\forall(\delta/\tau)',r'\sqrt{\delta/\tau}'),(r'\forall(\tau\delta)',r'\sqrt{\tau\delta}'))
after(335,graph('136.1',r"""\draw[photon] (0,1)--node[right=2pt] {$q$} (0,0);
\draw[electron,flow=.72] (0,0)--(-1.45,-4) node[left] {$p_2$};
\draw[electron,flow=.24] (1.45,-4) node[right] {$p_1$}--(0,0);
\foreach \i/\j/\k in {.22/.46/1,.35/.21/2,.48/.79/3,.61/.52/4}{
\draw[virtual] (1.45*\i,-4*\i) node[right=1pt] {$f_\k$}--(-1.45*\j,-4*\j);}"""))
line(342,lambda t:t.replace('int2',r'\mathrm{int}\,2').replace('}{2(p_1',r'}{\begin{gathered}2(p_1').replace(r'\cdot 2(p_2',r'\\ {}\cdot 2(p_2').replace('f_n^2}',r'f_n^2\end{gathered}}'))
edit(629,('_{int}',r'_{\mathrm{int}}'))
edit(630,(r'\sigma_{\epsilon l}',r'\sigma_{\mathrm{el}}'))
for i in pages:
 page(i,lambda t:t.replace('ie^2',r'\ii e^2'))


edit(631,(r'\sigma_{e1}',r'\sigma_{\mathrm{el}}'),(r'\dd o_n',r'\dd o_{\mathbf n}'))
after(391,graph('137.3',r"""\foreach \y/\i in {.86/e,-.86/\mu}{
\draw[fermion] (2.34,\y) node[right] {$p_{\i}$}--(0,\y);
\draw[fermion] (0,\y)--(-2.34,\y) node[left] {$p'_{\i}$};}
\draw[photon] (0,.86)--node[right=2pt] {$p_e-p'_e$} (0,-.86);"""))
two=r"""\draw[fermion] (3.2,.88) node[right] {$p_e$}--(1,.88);
\draw[fermion] (1,.88)--node[above=2pt] {$f$} (-1,.88);
\draw[fermion] (-1,.88)--(-3.2,.88) node[left] {$p'_e$};
\draw[photon] (1,.88)--node[right=2pt] {$p_e-f$} (1,-.88);
\draw[photon] (-1,.88)--node[left=2pt] {$f-p'_e$} (-1,-.88);
"""
after(404,graph('137.5',two+r"""\draw[fermion] (3.2,-.88) node[right] {$p_\mu$}--(1,-.88);
\draw[fermion] (1,-.88)--node[below=2pt] {$p_e+p_\mu-f$} (-1,-.88);
\draw[fermion] (-1,-.88)--(-3.2,-.88) node[left] {$p'_\mu$};"""))
after(406,graph('137.6',two+r"""\draw[fermion] (-3.2,-.88) node[left] {$p_\mu$}--(-1,-.88);
\draw[fermion] (-1,-.88)--node[below=2pt] {$p'_\mu-p_e+f$} (1,-.88);
\draw[fermion] (1,-.88)--(3.2,-.88) node[right] {$p'_\mu$};"""))
edit(633,(r'\geq',r'\gg'),(r'and so $\rho = f_\perp',r'and so $\rho = \mathbf{f}_\perp'))
edit(634,('by > simply','by $>$ simply'))
after(438,graph('137.14',r"""\foreach \x/\n in {0/1,4.3/2,9/3}{
\begin{scope}[shift={(\x,0)}]
\foreach \j in {1,...,\n}{\draw[virtual,line width=1.1pt] (\j,.57)--(\j,-.57);}
\foreach \j in {0,...,\n}{
 \draw[fermion] (\j+1,.57)--(\j,.57);
 \draw[fermion] (\j,-.57)--(\j+1,-.57);}
\end{scope}}
\node[left] at (0,.57) {$p'_e$};
\node[right] at (2,.57) {$p_e$};
\node[left] at (0,-.57) {$p_\mu$};
\node[right] at (2,-.57) {$p'_\mu$};
\foreach \x in {3.3,8.15}\node at (\x,0) {$+$};""",r'scale=.746,font=\footnotesize',r'\ii M_n=',r'+\dots'))
line(441,lambda t:t.replace(r'\[',r'\[\left.\begin{gathered} ').replace(r'\quad',r'\\').replace(r'\left. ', '').replace(r'\right\}',r'\end{gathered}\right\}'))
edit(636,(r'\pi i',r'\pi \ii'),(' e^{',r' \e^{'),('-iJ_1(iz)',r'-\ii J_1(\ii z)'))
edit(637,(r'\[\dd \sigma',r'\[\left.\begin{aligned} \dd \sigma'),(r'\sigma =',r'\sigma &='),(r'\quad \left. \begin{aligned}',r'\\'))

save()
