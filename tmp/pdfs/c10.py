from graph import *
for b in [958,964]:
 a,d,f=raw.splitlines()[b-1:b+2]
 edit(416,('\n'.join([a,d,f]),r'\[\begin{gathered}'+a[2:-8].replace(r'd_{\mathbf{k}}',r'\dd o_{\mathbf{k}}')+r' \\ '+d[2:-3].replace(r'\left\{',r'\Bigg\{')+r' \\ {}'+f[2:].replace(r'\right\}',r'\Bigg\}').replace(r'\tag',r'\end{gathered}\tag')) )
a,d=raw.splitlines()[973:975]
edit(417 if a in pages[417] else 416,(a+'\n'+d,r'\[\begin{gathered}'+a[2:-3].replace(r'\left\{',r'\Bigg\{',1)+r' \\ {}'+d[2:].replace(r'\left[',r'\Bigg[').replace(r'\right]',r'\Bigg]').replace(r'\right\}',r'\Bigg\}').replace(r'+ \frac{m^2 \omega}',r'\\ {}+ \frac{m^2 \omega}').replace(r'\tag',r'\end{gathered}\tag')))
line(1421,lambda t:t.replace(r'\left\{ &',r'\Bigg\{ &').replace(r' - \right.',r'').replace(r' - \\ & \left.',r' \\ &').replace(r'\right\}',r'\Bigg\}'))
edit(468,(r' - \right. \\',r' \right. \\'),(r'\tag{101.18}'+'\n'+r' \end{aligned}',r'\end{aligned}\tag{101.18}'))
for i in [368,369]:
 page(i,lambda t:t.replace(r'\gamma\rho',r'\gamma p').replace(r"(\gamma')",r"(\gamma)'").replace("(e')","(e)'"))
def wide(t,cut):
 return align(t.replace(r'\left\{',r'\biggl\{').replace(r'\right\}',r'\biggr\}'),cut)
line(45,lambda t:wide(t,r' + \left('))
edit(370,(r"\dd \omega'",r"\dd o'"),(r'd\vartheta',r'\dd\vartheta'))
fig=re.search(r'\\begin\{figure\}.*?\\end\{figure\}',pages[372],re.S)[0]
edit(372,(fig,''),('In the ultra-relativistic case, the cross',fig+'\nIn the ultra-relativistic case, the cross'),(r'\vartheta \ll',r'\vartheta \lesssim'),('and the cross-','and the'))
edit(373,('\nsection $','\ncross-section $'),(r'\theta \ll m',r'\theta \lesssim m'))
edit(374,(r'^{(\gamma)},',r"^{(\gamma)' },"),(r'{2}ia_',r'{2}\ii a_'))
line(132,lambda t:align(t,' - iQ').replace('- iQ','- iQ').replace('-iQ','-\\ii Q'))
line(171,lambda t:t.replace(r' + \right.',r'\right.').replace(r' + \\ & \left.',r' \\ & \left.'))
edit(376,('i(\\xi',r'\ii(\xi'),(r'i\xi',r'\ii\xi'))
edit(377,(r'd\vartheta',r'\dd\vartheta'))
edit(378,(r'of the $\xi_i$ to',r"of the $\xi_i'$ to"))
line(219,lambda t:align(t.replace(r"\mathbf{f}' \cdot \zeta'",r"\mathbf{f}' \cdot \zeta").replace(r'G_{ik} \xi_i \zeta_k',r"G_{ik} \zeta_i \zeta'_k"),r' + \mathbf{g} '))
def spin(t):
 return re.sub(r'\\(xi|zeta)\b(?![_}])',r'\\bm{\\\1}',t)
for i in range(375,380):page(i,spin)

for i in range(375,380):
 page(i,lambda t:re.sub(r"\\bm\{(\\(?:xi|zeta))\}'_",r"\1'_",t))
edit(381,(r'\mathbf{v}',r'\bm{\nu}'))
page(381,spin)
after(265,graph('88.1',r"""\foreach \x/\a/\b in {0/1/2,5/2/1}{
\begin{scope}[xshift=\x cm]
 \draw[fermion] (1.32,.43) node[right] {$p_-$} -- (0,.43);
 \draw[fermion] (0,.43)--(0,-.43);
 \draw[fermion] (0,-.43)--(1.32,-.43) node[right] {$-p_+$};
 \draw[photon] (0,.43)--(-1.32,.43) node[left] {$k_{\a}$};
 \draw[photon] (0,-.43)--(-1.32,-.43) node[left] {$k_{\b}$};
\end{scope}}"""))
edit(382,(r' + \right.',r' \right.'))
edit(383,(r'\sqrt{\tau(\tau - 1)}',r'\sqrt{\tau - 1}'),(r'v_+ \leq',r'v_+ \lesssim'))
edit(386,(' e^{-r/a}',r' \e^{-r/a}'))
after(370,r'\['+file('annihilation89',r"""
\draw[fermion] (1.14,.9) node[right] {$p_-$}--(0,.9);
\draw[fermion] (0,.9)--(0,0);
\draw[fermion] (0,0)--(0,-.9);
\draw[fermion] (0,-.9)--(1.14,-.9) node[right] {$-p_+$};
\foreach \y/\j in {.9/1,0/2,-.9/3}
  \draw[photon] (0,\y)--(-1.35,\y) node[left] {$k_\j$};""")+r'\]')
edit(387,(r'\dd^3 \mathbf{k}',r'\dd^3 k'),('photons $k_1$, $k_2$, $k_3$',r'photons $\mathbf{k}_1$, $\mathbf{k}_2$, $\mathbf{k}_3$'))
edit(388,(r'\rho_{\pm}',r'\rho_{\mp}'))
edit(389,(r'k\textsubscript{1}',r'$\mathbf{k}_1$'))
fig=re.search(r'\\begin\{figure\}.*?\\end\{figure\}',pages[389],re.S)[0]
edit(389,(fig,''),('The total annihilation',fig+'\nThe total annihilation'))
line(448,r'\[u(\hat{\mathbf p})=\begin{pmatrix}\sqrt{\hat H+m}\,w\\[3pt]\dfrac{1}{\sqrt{\hat H+m}}(\bm\sigma\cdot\hat{\mathbf p})w\end{pmatrix},\]')
edit(391,('Bafer','Baĭer'),(r'-i(\hbar)',r'-(\ii/\hbar)'),(r'\exp(iS',r'\exp(\ii S'))
edit(392,(r'i(i\hbar)',r'(\ii/\hbar)'))
for i in [391,392]:
 page(i,lambda t:t.replace(r'\hat{p}',r'\hat{\mathbf{p}}').replace(r'\hat{r}',r'\hat{\mathbf{r}}'))
edit(393,(r'\hat{p}',r'\hat{\mathbf{p}}'),(r'\hat{r}',r'\hat{\mathbf{r}}'),(r'\alpha \cdot',r'\bm{\alpha} \cdot'))
edit(394,(r'(i/\hbar)',r'(\ii/\hbar)'),(r'\{i(',r'\{\ii('))
def vec(t,chars):
 return re.sub(r'(?<![a-zA-Z\\])(['+chars+'])(?![a-zA-Z])',r'\\mathbf{\1}',t)
line(524,lambda t:vec(t.replace('w_b','w_i').replace('iB',r'\ii B').replace('vm','v m'),'ABpenv'))
line(525,lambda t:vec(t,'pk'))
line(526,lambda t:vec(t.replace('iB',r'\ii B').replace('aligned','gathered').replace('&=','=').replace(r'\frac{1}{2}',r'\tfrac12'),'ABe'))
edit(395,(r'\xi',r'\bm{\zeta}'),(r'\sigma',r'\bm{\sigma}'),(r'$\alpha$',r'$\bm{\alpha}$'),('R_1^*','R_2^*'),('$e$',r'$\mathbf{e}$'))
for n in [530,532,533,536]:
 line(n,lambda t:vec(t,'evnkr').replace(r'\sum_\mathbf{e}',r'\sum_{\mathbf{e}}').replace(r'\mathbf{v}^2 -','v^2 -'))
line(538,lambda t:t.replace(r'\quad (90.22) \end{aligned}',r'\end{aligned}\tag{90.22}').replace(r'n \cdot v',r'\mathbf{n}\cdot\mathbf{v}').replace('o_n',r'o_{\mathbf n}'))
edit(395,(r'(v_1 \cdot v_2 -',r'(\mathbf{v}_1 \cdot \mathbf{v}_2 -'))
edit(396,(r'o_n',r'o_{\mathbf n}'),(r'd\vartheta',r'\dd\vartheta'),(r'{ie^2',r'{\ii e^2'),('QM, b',r'QM, \S{}b'),(r'\sqrt{\pi\varepsilon^2}',r'\sqrt{\pi}\varepsilon^2'),(r'^{3/2}(m',r'^{2/3}(m'))
for i in [396,397]:page(i,lambda t:t.replace('I_{cl}',r'I_{\mathrm{cl}}'))
edit(398,(r'\zeta',r'\bm{\zeta}'),(' i(',r' \ii('),(' + \\\\\n',' \\\\\n'))
edit(399,(r'\mathbf{x}^2 = x_0',r'x^2 = x_0'),(r'\bm{\xi}',r'\bm{\zeta}'),('{2i}',r'{2\ii}'))
edit(401,(r'\dd \omega =',r'\dd w ='),(r'm, \dagger$',r'm$,'),('o_n',r'o_{\mathbf n}'))
page(401,lambda t:movenote(t,r'\omega \gg m$,','More precisely'))
edit(402,('QM, b.',r'QM, \S{}b.'),(' e^{-8',r' \e^{-8'))
edit(403,(r'\psi_i^*',r'\psi_f^*'),('-i ',r'-\ii '),(r'i\nu',r'\ii\nu'),('i(p',r'\ii(p'),(r'p\mathbf{r}','pr'),(r"p'\mathbf{r}","p'r"),('o_k',r'o_{\mathbf k}'),(r'\emph{bremsstrahlung}',r'\emph{brems\-strahlung}'))

line(718,lambda t:align(t,r' \times '))
edit(404,(r'A_f = e^{\pi\nu/2}',r"A_f = e^{\pi\nu'/2}"),(r'i(pr/r',r'\ii(p\mathbf{r}/r'),('iA_i',r'\ii A_i'))
edit(405,(r'-2\pi\nu}',r"-2\pi\nu'}"),(r'd\vartheta',r'\dd\vartheta'))
for i in (405,406):
 page(i,lambda t:re.sub(r"(F'*)\*",r"\1^*",t))
edit(406,(r'\dd \omega^\dagger',r'\dd \omega'),('bremstrahlung','bremsstrahlung'),(r'still with $\nu',r'still with $v'),(r'\cdot \cdot\}',r'\cdot \cdot \cdot\}'))
page(406,lambda t:movenote(t,r'frequency range $\dd \omega$','Formulae'))
for j in [759,765]:
 line(j,lambda t:t.replace('aligned','gathered').replace('&','').replace("v' > 1",r"v' \gtrsim 1"))
edit(407,(r"when $\nu' \ll v$",r"when $v' \ll v$"),(r"whole range of $\nu'$",r"whole range of $v'$"))
for i in range(404,408):
 page(i,lambda t:re.sub(r'(?<![a-zA-Z\\])i(?=\\nu|\(\\nu|\(p)',r'\\ii ',re.sub(r'(?<![a-zA-Z\\])e\^\{(?=[-2\\])',r'\\e^{',t)))


for i in (408,409):
 page(i,lambda t:re.sub(r'(?<![a-zA-Z\\])i(?=\\(?:rho|nu)|x\^3|a\\tau| \w?_0| \\log|\(1\+|})',r'\\ii ',re.sub(r'(?<![a-zA-Z\\])e\^',r'\\e^',t)))
line(819,lambda t:t.replace(r'{c}{\nu}',r'{c}{v}').replace(r'(2mc^2)\pi Z\alpha}',r'2mc^2}\pi Z\alpha'))
line(829,lambda t:t.replace(r'\mathbf{d}',r'\ddot{\mathbf{d}}'))
line(865,lambda t:gather(t.replace(r'\hat{D}',r'\dddot{\hat{D}}').replace(r'\left[',r'\Biggl[').replace(r'\right]',r'\Biggr]').replace(' - 9',r' \\ {}- 9').replace('x_k x_i','x_k x_l').replace(r'\frac{x_i}{r^3} \hat{p}_l',r'\frac{x_l}{r^3} \hat{p}_l').replace(r'\hat{p}_l \frac{x_i}{r^3}',r'\hat{p}_l \frac{x_l}{r^3}')))
edit(411,(r'\ddot{D}',r'\dddot{D}'),(r"'\mathbf{p}}|",r"'\mathbf{p}}|") if False else (r"'|\mathbf{p}",r"'\mathbf{p}"),(r'The operator $\hat{D}',r'The operator $\dddot{\hat{D}}'),(r'\dd^3p',r'\dd^3\mathbf{p}'))


edit(412,('Fields, $69$',r'\emph{Fields}, \S{}69'),(' + ipr',' + \\ii pr'),('signs + and -','signs $+$ and $-$'),(r'\sqrt{(4\pi v)}',r'\sqrt{4\pi v}'))
edit(413,('-4i ',r'-4\ii '),(r'$e^{-\delta',r'$\e^{-\delta'),(r"f \e^{\ii \mathbf{p}' r}",r"f \e^{\ii p r}"),(r"f \e^{-\ii \mathbf{p}' r}",r"f \e^{-\ii p' r}"))
for i in (413,414):page(i,lambda t:t.replace('_{el}',r'_{\mathrm{el}}').replace('_{rad}',r'_{\mathrm{rad}}'))
after(932,graph('93.2',r"""\foreach \x/\s/\f in {0/-1/f',5/1/f}{
 \begin{scope}[xshift=\x cm]
 \draw[fermion] (1.48,-.93) node[right] {$p$} -- (.65,0);
 \draw[fermion] (.65,0) -- node[below=2pt] {$\f$} (-.65,0);
 \draw[fermion] (-.65,0) -- (-1.48,-.93) node[left] {$p'$};
 \draw[photon] ({.65*\s},0) -- ({1.48*\s},.93) node[above] {$k$};
 \draw[photon] ({-1.48*\s},.93) node[above] {$q$} -- ({-.65*\s},0);
 \end{scope}
}""",r'font=\normalsize'))


edit(417,(r'\theta \ll m',r'\theta \lesssim m'))
for i in (418,421):edit(i,(r' - \right. \\',r' \right. \\'))
edit(418,(r'\ll m/\varepsilon',r'\lesssim m/\varepsilon'),(r'whole region $\delta \ll',r'whole region $\delta \lesssim'))
edit(419,(r'r_\varepsilon^2',r'r_e^2'),(r'\sqrt{[2m(\varepsilon - \omega)]} \dd \omega}{m}',r'\sqrt{2m(\varepsilon - \omega)}}{m}\frac{\dd \omega}{\varepsilon}'),('(0, e^',r'(0, \mathbf{e}^'),('where $e^{(1)}$, $e^{(2)}$',r'where $\mathbf{e}^{(1)}$, $\mathbf{e}^{(2)}$'))
edit(420,(r'\nu_\alpha',r'v_\alpha'),(r'\ll 1/a',r'\lesssim 1/a'))
edit(421,(r'\ll 1/a',r'\lesssim 1/a'),(r'\gg a m',r'\gtrsim a m'))


edit(423,(r'\bar{\theta}^2',r'\overline{\theta^2}'),(r'\sigma_i =',r'\sigma_t ='))
edit(424,(r' - \right.',r' \right.'),(r' + \right.',r' \right.'),(r'p_-^2 \sin^2 \theta_-) - \frac{2p',r'p_-^2 \sin^2 \theta) - \frac{2p'),(r'\varepsilon_- - p_-^2}{p_-^3}',r'\varepsilon_- - p^2}{p_-^3}'))
line(1130,lambda t:gather(t.replace(r'\left\{',r'\Bigg\{').replace(r'\right\}',r'\Bigg\}').replace(r' + \left(',r' \\ {}+ \left(')))
edit(425,(r'\ll m/\varepsilon',r'\lesssim m/\varepsilon'))
edit(426,(r'v_0 \ll',r'v_0 \lesssim'),('e^{-2',r'\e^{-2'),(r'}}.\tag{94.12}',r'}};\tag{94.12}'))


edit(427,(r'\theta \ll m',r'\theta \lesssim m'),(r'(\alpha \cdot',r'(\bm{\alpha} \cdot'))
for s in '+-':edit(428,('p_'+s+r' \mathbf{r}','p_'+s+' r'))
edit(429,('Bařer','Baier'),(r'$\alpha =',r'$\bm{\alpha} ='),(r'\[\delta_{\pm}',r'\[\bm{\delta}_{\pm}'),(r'm\delta_',r'm\bm{\delta}_'))
page(429,lambda t:re.sub(r'\\gamma(?!\^0)',r'\\bm{\\gamma}',t))
edit(430,('^{iv}',r'^{\ii\nu}'),(r'm \delta_\pm',r'm \bm{\delta}_\pm'),(r' + \right. \\',r' \right. \\'))
edit(431,(r'\varepsilon+}',r'\varepsilon_+}'),('(I) 1',r'(\mathrm{I})\; 1'),('(II) 1',r'(\mathrm{II})\; 1'),('_{II} ',r'_{\mathrm{II}} '),('_I ',r'_{\mathrm{I}} '))
for i in range(428,432):
 page(i,lambda t:re.sub(r'(?<![a-zA-Z\\])i(?=\\nu|\\bm|\(p)',r'\\ii ',t).replace(r' = e^{',r' = \e^{').replace(r'&= e^{',r'&= \e^{'))


edit(432,(r' + \right. \\',r' \right. \\'),(r'\sqrt{z} [z(1-z)]',r'\sqrt{z(1-z)}'))
line(1285,r"""\[M_{fi} = \int \psi_{\varepsilon'\mathbf{p}'}^{(-)*}(\bm{\alpha} \cdot \mathbf{e}^*) \e^{-\ii\mathbf{k} \cdot \mathbf{r}} \psi_{\varepsilon\mathbf{p}}^{(+)} \dd^3x;\tag{96.1}\]""")
edit(433,(r'\varepsilon+}',r'\varepsilon_+}'))
edit(434,(')(V. N. Bařer',') (V. N. Baier'),(r'(I) m \geq q_\perp \geq',r'(\mathrm{I})\; m \gtrsim q_\perp \gg'),('(II) q',r'(\mathrm{II})\; q'),(r'\frac{\mathbf{p}}{r}',r'\frac{\bm{\rho}}{r}'),(r'where $\mathbf{p}$ is a vector lying in the xy',r'where $\bm{\rho}$ is a vector lying in the $xy$'),(r'and $\mathbf{r}$ on',r'and $r$ on'),(r'\[\mathbf{r}',r'\[r')) 
line(1308,lambda t:t.replace(r'-\mathbf{p} \int',r'-\bm{\rho} \int').replace(r'\mathbf{r}',r'r'))
edit(435,(r'a(\mathbf{p})',r'a(\bm{\rho})'),(r'\nu\mathbf{p}',r'\nu\bm{\rho}'),(r'\frac{\mathbf{p}}{\rho^2}',r'\frac{\bm{\rho}}{\rho^2}'),(r'2\mathbf{p}\nu',r'2\bm{\rho}\nu'),(r'\Delta',r'\bm{\Delta}'),(r'\nu/\mathbf{r}',r'\nu/r'))


edit(436,(r'a(\mathbf{p})',r'a(\bm{\rho})'),(r'but not of $\mathbf{p}',r'but not of $\bm{\rho}'),(r'\cdot \Delta',r'\cdot \bm{\Delta}'),(r'2i\chi',r'2\ii\chi'))
for j in (1346,1347,1348,1351,1353,1355):
 line(j,lambda t:re.sub(r"\\mathbf{p}(?!')",r"\\bm{\\rho}",t))
edit(437,(r'\dd^2p',r'\dd^2\rho'),(r'-i \int',r'-\ii \int'))
edit(438,(r'\mathbf{p}',r'\bm{\rho}'),(r'a(q_',r'a(\mathbf{q}_'),('xy-plane','$xy$-plane'),(r'i\nu',r'\ii\nu'),(r'e^{-2',r'\e^{-2'))
edit(439,(r"\psi_{\varepsilon\mathbf{p}'}",r"\psi_{\varepsilon'\mathbf{p}'}"))


edit(440,('M_{ff}^{pp}',r'M_{fi}^{\mathrm{pp}}'))
brems=r"""\foreach \x/\s in {0/-1,5.8/1}{
 \begin{scope}[xshift=\x cm]
 \draw[fermion] (1.71,.45) node[right] {$p_1$} -- (.57,.45);
 \draw[fermion] (.57,.45) -- (-.57,.45);
 \draw[fermion] (-.57,.45) -- (-1.71,.45) node[left] {$p'_1$};
 \draw[virtual] ({-.57*\s},.45) -- ({-.57*\s},-.45);
 \draw[photon] ({.57*\s},.45) -- ({.57*\s},1.35) node[right] {$k$};
 \draw[fermion] ({-.57*\s+1.1},-.45) node[right] {$p_2$} -- ({-.57*\s},-.45);
 \draw[fermion] ({-.57*\s},-.45) -- ({-.57*\s-1.1},-.45) node[left] {$p'_2$};
 \end{scope}
}"""
def swap(t):
 return t.replace('_1$', '_X$').replace('_2$', '_1$').replace('_X$', '_2$')
after(1413,graph('97.1a',brems)+'\n'+graph('97.1b',swap(brems),'yscale=-1'))
after(1483,r'\['+file('exchange97',brems.replace('0/-1,5.8/1','0/1').replace("p'_1","p'_X").replace("p'_2","p'_1").replace("p'_X","p'_2"))+r'\]')
after(1490,graph('97.18',r"""\foreach \x/\s in {0/-1,5.8/1}{
 \begin{scope}[xshift=\x cm]
 \draw[virtual] (0,.45)--(0,-.45);
 \draw[photon] ({.87*\s},.45)--({.87*\s},1.42) node[right] {$k$};
 \draw[electron,flow=.24] (1.58,.45) node[right] {$p_-$} -- (0,.45);
 \draw[electron,flow=.85] (0,.45) -- (-1.58,.45) node[left] {$-p_+$};
 \draw[fermion] (1.58,-.45) node[right] {$p'_-$} -- (0,-.45);
 \draw[fermion] (0,-.45) -- (-1.58,-.45) node[left] {$-p'_+$};
 \end{scope}
}"""))
for i in (441,444): edit(i,('Bařer','Baier'))
edit(442,(r'\varepsilon \sim \omega \gg m',r'\varepsilon - \omega \gg m'),(r'-\mathbf{q}^2 =',r'-q^2 ='))
edit(443,(r'\ll m/',r'\lesssim m/'),(r"2\epsilon'},\tag{97.9}",r"2\epsilon},\tag{97.9}"),(r'the term $p_\parallel',r"the term $p'_\parallel"))
branch=r"""\draw[fermion] (-1.6,0)--node[below=2pt] {$p$} (-3.2,0);
\node at (-.55,0) {by};
\draw[fermion] (3.45,0)--node[below=2pt] {$p$} (2,0);
\draw[fermion] (2,0)--node[below=2pt] {$p-k$} (.55,0);
\draw[photon] (2,0)--(1.15,1.01) node[left] {$k$};"""
after(1507,graph('98.2',branch))
after(1515,r'\['+file('emission98',branch.replace('$p$',"$p'$").replace('$p-k$',"$p'$").replace("{$p'$} (2,0)",r"{$p'+k$} (2,0)"))+r'\]')
edit(446,('M_{fi}^{(e)}',r'M_{fi}^{(\mathrm{el})}'))
edit(447,('_{el}',r'_{\mathrm{el}}'),('^{(el)}',r'^{(\mathrm{el})}'))


edit(440,(r'\section{Electron-electron',r'\Needspace{22\baselineskip}'+'\n'+r'\section{Electron--electron'))
after(1563,r'\['+file('twophotons98',r"""\foreach \x/\a/\b in {0/1/2,6.15/2/1}{
 \begin{scope}[xshift=\x cm]
 \draw[fermion] (2,0) -- node[below=2pt] {$p$} (.7,0);
 \draw[fermion] (.7,0) -- node[below=2pt] {$p-k_\a$} (-.7,0);
 \draw[fermion] (-.7,0) -- node[below=2pt] {$p-k_1-k_2$} (-2.6,0);
 \draw[photon] (.7,0)--(-.15,1.04) node[left] {$k_\a$};
 \draw[photon] (-.7,0)--(-1.55,1.04) node[left] {$k_\b$};
 \end{scope}
}
\node at (2.76,0) {and};""")+r'\]')
line(1570,lambda t:t.replace(r'e^\dagger',r'e_1^*').replace(r'e^\ddagger',r'e_2^*'))
edit(450,(r'\geq ',r'\gtrsim '),(r'e^{-\bar',r'\e^{-\bar'))
edit(451,(r'\dd \omega_k',r'\dd o_{\mathbf{k}}'),(r'\dd \omega}{\theta^4',r'\dd o}{\theta^4'),(r'\[F(\xi) =',r'\[\left. \begin{aligned} F(\xi) &='),(r'\quad \left. \begin{aligned} \xi',r'\\ \xi'),('Bařer','Baier'))
page(451,lambda t:movenote(t,r'\problems','The following applications'))
for i in range(448,465):
 page(i,lambda t:t.replace('_{el}',r'_{\mathrm{el}}').replace('^{(el)}',r'^{(\mathrm{el})}'))


after(1633,graph('99.1',r"""\foreach \x/\lab in {0/a,4.5/b}{
 \begin{scope}[xshift=\x cm]
  \draw[fermion] (1.05,1.12) node[right] {$q$} -- (0,0);
  \draw[external,fill=FieldTeal!15] (-.04,-.04)--(-.89,.8)--(-.97,.70)--(-1.07,1.1)--(-.68,1.01)--(-.78,.91)--(.05,.06)--cycle;
  \node[left] at (-1.07,1.1) {$Q$};
  \draw[photon] (0,-1.25)--node[right=2pt] {$k$} (0,0);
  \draw[electron,fill=white] (0,0) circle (.26);
  \node at (-1.42,-1) {(\lab)};
 \end{scope}
}
\draw[fermion] (5.5,-2.09) node[right] {$p$} -- (4.5,-1.25);
\draw[fermion] (4.5,-1.25) -- (3.50,-2.09) node[left] {$p'$};"""))
edit(453,(r'\sqrt{(4\pi)(e_\mu J^\mu)}',r'\sqrt{4\pi}(e_\mu J^\mu)'))
edit(454,(r'M_{fi}^{(\gamma)}','M_{fi}^{(r)}'))


edit(456,(r"and $\omega_1'$ in the frames",r"and $\omega'$ in the frames"),(r"m^2 \omega_1'^2",r"m^2 \omega'^2"),('_{sc}',r'_{\mathrm{sc}}'),('_{br}',r'_{\mathrm{br}}'))
after(1754,graph('100.1',r"""\foreach \x/\lbl in {0/a,5.6/b}{
 \begin{scope}[xshift=\x cm]
 \draw[fermion] (1.73,1.64)--(.66,1.64);
 \draw[fermion] (.66,1.64)--(-.32,1.64);
 \draw[virtual] (-.67,.82)--(-.67,0);
 \node at (0,-.79) {(\lbl)};
 \end{scope}}
\draw[virtual] (.66,1.64)--(.66,0);
\draw[fermion] (.22,.82)--(-.67,.82);
\draw[fermion] (-.67,.82)--(-1.6,.82);
\draw[fermion] (1.72,0)--node[below=2pt] {$-p_+$} (.66,0);
\draw[fermion] (.66,0)--(-.67,0);
\draw[fermion] (-.67,0)--node[below=2pt] {$p_-$} (-1.6,0);
\begin{scope}[xshift=5.6cm]
 \draw[virtual] (.66,1.64)--(.66,.82);
 \draw[fermion] (1.72,.82)--(.66,.82);
 \draw[fermion] (.66,.82)--(-.67,.82);
 \draw[fermion] (-.67,.82)--(-1.62,.82);
 \draw[fermion] (.27,0)--node[below=2pt] {$-p_+$} (-.67,0);
 \draw[fermion] (-.67,0)--node[below=2pt] {$p_-$} (-1.62,0);
\end{scope}"""))
after(1758,graph('100.2',r"""\foreach \x/\a/\b in {0/1/2,5.6/2/1}{
 \begin{scope}[xshift=\x cm]
 \draw[fermion] (1.77,0)--node[below=2pt] {$-p_+$} (.56,0);
 \draw[fermion] (.56,0)--node[below=2pt] {$p$} (-.56,0);
 \draw[fermion] (-.56,0)--node[below=2pt] {$p_-$} (-1.77,0);
 \draw[photon] (-.56,1.3) node[right] {$q^{(\a)}$} -- (-.56,0);
 \draw[photon] (.56,1.3) node[right] {$q^{(\b)}$} -- (.56,0);
 \end{scope}}"""))
edit(459,(r'\mathbf{p} \equiv',r'\bm{\rho} \equiv'),('e^{iqx_0}',r'\e^{\ii qx_0}'))
after(1791,graph('100.6',swap(brems).replace(r'\draw[photon] ({.57*\s},.45) -- ({.57*\s},1.35) node[right] {$k$};',r"""\draw[virtual] ({.57*\s},.45) --node[right] {$k$} ({.57*\s},1.35);
 \draw[fermion] ({.57*\s+.97},1.35) node[right] {$-p_+$} -- ({.57*\s},1.35);
 \draw[fermion] ({.57*\s},1.35) -- ({.57*\s-.97},1.35) node[left] {$p_-$};"""),'yscale=-1'))
line(1853,lambda t:align(t.replace('ie ',r'\ii e ').replace('iqx',r'\ii qx'),r' \times '))


edit(461,(r'\bar{u} - \gamma',r'\bar{u}_- \gamma'),(r'\gamma \cdot \mathbf{Q}',r'\bm{\gamma} \cdot \mathbf{Q}'),('[-ie(',r'[-\ii e('))
line(1818,lambda t:gather(t.replace(r'\left[',r'\Bigg[').replace(r'\right]',r'\Bigg]').replace(r' + 2(',r' \\ {}+ 2(')))
edit(462,(r'\mathbf{M}','M'))


edit(464,(r"4-momentum $k^\mu",r"4-momentum $k^{\mu\prime}"),(r'\bar{\psi}_p(',r"\bar{\psi}_{p'}("),('-ie ',r'-\ii e '))
edit(465,(r'2i}',r'2\ii}'),(r'is\phi',r'\ii s\phi'))
edit(467,('(1+u)^3','(1+u)^2'),(r'\begin{gathered} u =',r'\left.\begin{gathered} u ='),(r'\quad \left. \right\} \\ z',r'\\ z'),(r'\end{gathered}\tag{101.16}',r'\end{gathered}\right\}\tag{101.16}'))
edit(468,(r' -ie ',r' -\ii e '),(' + ie^2',r' + \ii e^2'),(' - ipx',r' - \ii px'))


edit(451,(r'\problems\fn{The following applications',r'\par\Needspace{13\baselineskip}\medskip\centerline{\scshape Problems\footnotemark}\footnotetext{The following applications'))

save()
