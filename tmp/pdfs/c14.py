from graph import *

after(14,graph('138.2',r"""\draw[photon] (0,1.19)--node[right=2pt] {$q$} (0,0);
\draw[fermion] (1.23,-1.4) node[right] {$p_1$}--(0,0);
\draw[fermion] (0,0)--(-1.23,-1.4) node[left] {$p_2$};
\node[vertex,inner sep=2pt] at (0,0) {};"""))
line(51,lambda t:t.replace('S^I','S^J'))
line(52,lambda t:t.replace('S^I','S^1').replace('} \\frac','}\\,\\frac'))
edit(642,(r'\Sigma',r'\bm{\Sigma}'))
edit(643,(r'e^{-\kappa',r'\e^{-\kappa'))
after(97,graph('139.2',r"""\exchangegraph{p'_e}{p_e}{p'_h}{p_h}{q}
\node[above=1pt] at (0,.48) {$\gamma$};
\node[vertex,inner sep=2pt] at (0,-.48) {};
\node[below=3pt] at (0,-.48) {$\Gamma$};""",r'scale=1.4'))
line(108,lambda t:gather(t.replace(r' \times',r' \\ {}\times')))
edit(644,(r'\cos e^{2\frac{1}{2}\vartheta}',r'\operatorname{cosec}^2\tfrac12\vartheta'))
edit(645,(r'] - \right.',r'] \right.'))


def scatter(case=''):
 body=[]
 for s in (1,-1):
  for y in (1,-1):
   label='p'+("'" if s<0 else '')+('_1' if y>0 else '_2')
   arm=case=='a' and s>0 or case=='b' and s<0
   a=f'({1.66*s},{1.55*y})'+((' node['+('right' if s>0 else 'left')+'] {$'+label+'$}') if case!='empty' else '')
   b='(0,0)'
   if y>0 and arm:
    b=f'({.92*s},.859)'
    body.append(r'\draw[photon] '+b+'--(0,1.8) node[above] {$k$};')
    body.append(r'\node[vertex,inner sep=2pt] at '+b+' {};')
    body.append(r'\draw[electron,flow='+('.33] '+b+'--(0,0);' if s>0 else '.79] (0,0)--'+b+';'))
    body.append(r'\node['+('right' if s>0 else 'left')+'] at ('+str(.76*s)+',.31) {$'+label+('-k' if s>0 else '+k')+'$};')
   body.append(r'\draw[electron,flow='+('.42] '+a+'--'+b if s>0 else '.68] '+b+'--'+a)+';')
 if case=='empty':body.append(r'\draw[virtual,flow=.72] (0,0)--(0,2.1);')
 body.append(r'\node[proper,minimum size=9mm,preaction={fill=white}] at (0,0) {};')
 if case in ('a','b'):body.append(r'\node at (0,-1.82) {('+case+')};')
 return '\n'.join(body)
after(161,graph('140.2',r'\begin{scope}'+scatter('a')+r'\end{scope}\begin{scope}[xshift=6.3cm]'+scatter('b')+r'\end{scope}'))
edit(647,('\n(140.3)\n','\n'+graph('140.3',scatter('empty'),'scale=.74')+'\n'))
after(172,graph('140.5',scatter(),'scale=.82',r'\ii M_{fi}^{(\mathrm{el})}='))
edit(647,(r'\[iM',r'\[\ii M'),(r'i\Gamma',r'\ii \Gamma'))
line(201,lambda t:t.replace(r"\partial p'_1",r'\partial p_1^\nu'))
line(203,lambda t:t.replace(r"p'_1",r'p_1^\nu',1).replace(r"p'_1",r'p_1^\mu'))
line(205,r"\[M_{fi}^{(0)} = Z_1 e\sqrt{4\pi}\, e_\mu^*(\hat d_1^\mu + \hat d_1^{\prime\mu})\,M_{fi}^{(el)}.\tag{140.12}\]")
for i in pages:
 page(i,lambda t:t.replace('(el)',r'(\mathrm{el})'))


after(222,graph('141.2',r"""\foreach \x/\tag/\p in {0/a/{p+k},5/b/{p-k'}}{
 \begin{scope}[shift={(\x,0)}]
 \draw[fermion] (.92,0)--node[below=2pt] {$\p$} (-.92,0);
 \draw[fermion] (1.64,-1.22) node[right] {$p$}--(.92,0);
 \draw[fermion] (-.92,0)--(-1.64,-1.22) node[left] {$p'$};
 \ifnum\x=0
 \draw[photon] (1.64,1.22) node[right] {$k$}--(.92,0);
 \draw[photon] (-.92,0)--(-1.64,1.22) node[left] {$k'$};
 \else
 \draw[photon] (-1.64,1.22) node[left] {$k$}--(-.92,0);
 \draw[photon] (.92,0)--(1.64,1.22) node[right] {$k'$};
 \fi
 \foreach \s in {-.92,.92}\node[vertex,inner sep=2pt] at (\s,0) {};
 \node at (0,-1.55) {(\tag)};
 \end{scope}}
\begin{scope}[shift={(9.64,0)}]
\draw[electron,flow=.39] (1.19,-1.22) node[right] {$p$}--(0,0);
\draw[electron,flow=.74] (0,0)--(-1.19,-1.22) node[left] {$p'$};
\draw[virtual,flow=.39] (1.19,1.22) node[right] {$k$}--(0,0);
\draw[virtual,flow=.74] (0,0)--(-1.19,1.22) node[left] {$k'$};
\node[proper,preaction={fill=white}] at (0,0) {};
\node at (0,-1.55) {(c)};
\end{scope}""".replace(r'\tag',r'\panel'),r'scale=.86'))
edit(650,('correactions','corrections'),(r"S''^\mu",r"S'^\mu"),(r"S''^\nu",r"S^\nu"),(r"S'^\nu",r"S^\nu"),("(p' - k')","(p' - k)"),(r"+ 2p'^\nu",r"+ 2p^\nu"),(r"k') - 2p'^\nu",r"k') - 2p^\mu"),(r'] - \\',r'] \\'))
edit(651,("p'e'*",r"p'e'^{*}"),(r'M_{\text{an}}^2',r'M\mu_{\text{an}}^2'),(r'\pi i ',r'\pi \ii '),(r"\dd \omega';",r"\dd o';"))
after(270,graph('142.1',r"""\draw[photon] (0,0)--(0,1.43) node[right] {$k$};
\draw[fermion] (1.32,-.84) node[right] {$p_1$}--(0,0);
\draw[fermion] (0,0)--(-1.32,-.84) node[left] {$p_2$};
\node[vertex,inner sep=2pt] at (0,0) {};"""))
edit(653,('l-1 & & 1','l-1 & 1 & l'),('Q_{l-m}', 'Q_{l,-m}'))


edit(656,('\n(1)\n','\n'+r'\['+file('conversion142',r"""\draw[fermion] (1.35,1.32) node[right] {$p$}--(0,.61);
\draw[fermion] (0,.61)--(-1.35,1.32) node[left] {$p'$};
\draw[photon] (0,-.61)--node[right=2pt] {$q$} (0,.61);
\draw[fermion] (1.35,-1.32) node[right] {$p_1$}--(0,-.61);
\draw[fermion] (0,-.61)--(-1.35,-1.32) node[left] {$p_2$};
\node[vertex,inner sep=2pt] at (0,-.61) {};""")+r'\tag{1}\]'+'\n'))
edit(658,(r'\geq m',r'\gg m'),(r'J_{fi}^{\nu} *',r'J_{fi}^{\nu *}'))
line(433,graph('144.1',r"""\draw[fermion] (1,1) node[right] {$p_-$}--(0,0);
\draw[fermion] (0,0)--(-1,1) node[left] {$-p_+$};
\draw[virtual] (0,0)--(0,-1.23);
\draw[electron,line width=1.6pt] (0,-1.23)--(0,-2.04);
\node[vertex,inner sep=2pt] at (0,-1.23) {};"""))
edit(659,('_{el}',r'_{\mathrm{el}}'))
line(447,lambda t:t.replace('p^','p_-^'))
for n in (660,661):
 edit(n,(r'\mathcal{P}',r'\mathscr{P}'),(r'\text{im }',r'\operatorname{im} '))

save()
