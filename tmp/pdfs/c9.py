from graph import *
after(6,graph('80.1',r"""
\draw[photon] (0,1.16) -- node[right=2pt] {$q$} (0,0);
\draw[fermion] (1.05,-.64) node[below] {$p$} -- (0,0);
\draw[fermion] (0,0) -- (-1.05,-.64) node[below] {$p'$};"""))
edit(333,('q^4',r'\mathbf{q}^4'),('p^4',r'\mathbf{p}^4'),(r'\sin^{-4\frac{1}{2}}',r'\sin^{-4}\tfrac{1}{2}'),(r'\leq m/',r'\lesssim m/'),(r'\varepsilon p}',r'\varepsilon\mathbf{p}}'),(r'p \cdot r',r'\mathbf{p}\cdot\mathbf{r}'),(r'\alpha \cdot',r'\bm{\alpha} \cdot'))
edit(334,('-i(',r'-\ii('))
edit(335,(r'\zeta',r'\bm{\zeta}'),(r'\sigma ',r'\bm{\sigma} '))
def bracedsplit(t,cut,split=' = '):
 return align(t.replace(r'\left\{',r'\biggl\{').replace(r'\right\}',r'\biggr\}'),cut,split)
line(96,lambda t:bracedsplit(t,r' - \frac{1}{tu}',r' \rightarrow '))
for n in [108,136]:
 line(n,lambda t:bracedsplit(t.replace(r'\frac{1}{2}',r'\tfrac12'),r' + \frac{1}{u^2}'))
line(112,lambda t:gather(t.replace(r'\[',r'\[\left.').replace(r'\quad -',r'\\ -').replace(r'\tag',r'\tag')).replace(r'\end{gathered}',r'\end{gathered}\right\}').replace(r'\begin{gathered}\left.',r'\left.\begin{gathered}'))
line(114,lambda t:align(t,r' = \left(').replace(r'\dd o = ',r'\dd o \\ &= '))
line(128,lambda t:t.replace(r'r_e^2 \dd \Delta}',r'r_e^2}'))
line(134,lambda t:t.replace("p'_-","p'_+"))
line(135,lambda t:t.replace(r'If \emph{ee}',r'If $ee$').replace(r'\emph{ee}',r'$\bar e e$'))
line(146,lambda t:bracedsplit(t,r' + \frac{12'))
edit(339,(r'\sin^{-4\frac{1}{2}}',r'\sin^{-4}\tfrac12'))
line(148,r'\[\dd \sigma_{e\bar e} = \cos^4 \tfrac12\theta\,\dd \sigma_{ee} \quad (\text{ultra-relativistic}).\tag{81.21}\]')
line(157,lambda t:bracedsplit(t,r' - \frac{2\gamma}{'))
line(171,lambda t:t.replace(r'\left\{',r'\biggl\{').replace(r'\right\}',r'\biggr\}').replace(r' - \frac{2}{tu}',r' \\ &\qquad {}- \frac{2}{tu}'))
edit(340,(r'\bm{\xi}',r'\bm{\zeta}'))
edit(341,(r"\xi'^{(f)}",r"\xi_1^{(f)}"),(r'\xi',r'\bm{\zeta}'),(r'\approx e^2',r'\approx \varepsilon^2'),(r'\uparrow /',r'{\uparrow\uparrow} /'),(r'\Downarrow',r'{\uparrow\downarrow}'))
line(198,lambda t:t.replace(r'i^2',r'\ii^2').replace(r'e_{\sigma\mu\nu}',r'e_{\sigma\mu\tau\nu}').replace(r'\delta_\nu^\rho \delta_\tau^\mu - \delta_\nu^\mu \delta_\tau^\rho',r'\delta_\sigma^\rho \delta_\tau^\lambda - \delta_\tau^\rho \delta_\sigma^\lambda'))
line(210,r"""\[|M_{fi}|^2 \rightarrow 16\pi^2 e^4 \left\{ \frac{1}{t^2} \tr (\rho'_- \gamma^\mu \rho_- \gamma^\nu) \tr (\rho_+ \gamma_\mu \rho'_+ \gamma_\nu) - \frac{1}{tu} \tr (\rho'_- \gamma^\mu \rho_- \gamma^\nu \rho_+ \gamma_\mu \rho'_+ \gamma_\nu) + \dots \right\};\]""")
edit(342,(r"and $\rho'$",r"and $\rho'_-$"),(r"\rho' &=",r"\rho'_- &="),(r"\gamma p',",r"\gamma p'_-,"))
line(220,lambda t:t.replace(r'\[',r'\[\left.').replace(r'\quad \left. \right',r'\right'))
edit(343,(r'\uparrow /',r'{\uparrow\uparrow} /'),(r'\Downarrow',r'{\uparrow\downarrow}'),(r'$v_\mu =',r'$\mathbf{v}_\mu ='))
edit(344,('(I)',r'\text{(I)}\quad'),('(II)',r'\text{(II)}\quad'))
edit(345,(r'-(i/m)',r'-(\ii/m)'),(r'2i\hat{f}',r'2\ii\hat{\dot f}'))
edit(346,(r'2i(\dot',r'2\ii(\dot'),(r'd\vartheta',r'\dd\vartheta'),('the x-axis','the $x$-axis'))
edit(348,(r'|\mathbf{q}|_',r'|q^2|_'))
edit(349,(r'2\Delta_{\max} m}',r'2\Delta_{\max} m^2}'))
edit(350,(r'|q^2|/2m^2',r'|q^2|_1/2m^2'))
after(415,r'\['+file('breit83',r"""\exchangegraph{p'_1}{p_1}{p'_2}{p_2}{q}""",'yscale=-1')+r'\]')
# Reverse only the photon with respect to the standard diagram.
p=Path('figures/breit83.tex')
p.write_text(p.read_text().replace('yscale=-1','photon/.style={virtual,flow=.56}').replace(r"\exchangegraph{p'_1}{p_1}{p'_2}{p_2}{q}",r"""
\draw[fermion] (1.15,1.06) node[right] {$p_1$} -- (0,.48);
\draw[fermion] (0,.48) -- (-1.15,1.06) node[left] {$p'_1$};
\draw[fermion] (1.15,-1.06) node[right] {$p_2$} -- (0,-.48);
\draw[fermion] (0,-.48) -- (-1.15,-1.06) node[left] {$p'_2$};
\draw[photon] (0,-.48) -- node[right=2pt] {$q$} (0,.48);"""))
line(418,r"""\[\left.\begin{aligned}M_{fi} &= e^2(\bar{u}'_1\gamma^\mu u_1)D_{\mu\nu}(q)(\bar{u}'_2\gamma^\nu u_2), \\ q &= p'_1 - p_1 = p_2 - p'_2;\end{aligned}\right\}\tag{83.1}\]""")
line(419,'')
edit(351,('^{(0)*}',r'^{(0)\prime *}'))
line(440,r'\[u=\sqrt{2m}\begin{pmatrix}(1-\mathbf p^2/8m^2c^2)w\\(\bm\sigma\cdot\mathbf p/2mc)w\end{pmatrix}.\tag{83.7}\]')
edit(352,("'_1 *",r'_1^{\prime *}'),("'_2 *",r'_2^{\prime *}'),(r'\gamma u_',r'\bm{\gamma} u_'),(r'\alpha u_',r'\bm{\alpha} u_'),(r'- \right.',r'\right.'),(r'+ \right.',r'\right.'))
edit(353,(r'{\mathbf{r}^',r'{r^'),(r'{2\mathbf{r}}','{2r}'),(r'}{\mathbf{r}}',r'}{r}'))
edit(354,(r'\nabla)} \frac{1}{r}',r'\nabla)\frac{1}{r}}'),(r'\Delta \frac{1}{r}',r'\nabla^2 \frac{1}{r}'))
after(487,r'\['+file('exchange83',Path('figures/breit83.tex').read_text().split('\n',1)[1].split(r'\end{tikz')[0].replace("p'_1","p'_x").replace("p'_2","p'_1").replace("p'_x","p'_2").replace(r'\draw[photon] (0,-.48) -- node[right=2pt] {$q$}',r'\draw[virtual] (0,-.48) --'))+r'\]')
for i in (354,355):
 page(i,lambda t:re.sub(r' [+-] (\\\\\s*&\\quad [+-])',r' \1',t))
edit(355,(r'\hat{p}',r'\hat{\mathbf{p}}'),(r'\sigma_',r'\bm{\sigma}_'),("p')","p'_-)" ))
for n in ('17','18'):
 edit(355,(r'\quad (83.'+n+')\n '+r'\end{aligned}',r'\end{aligned}\tag{83.'+n+'}'))
edit(356,(r'w_+^{(0)}',r'w^{(0)}'),(r'\gamma u',r'\bm{\gamma} u'),(r'\alpha u',r'\bm{\alpha} u'),(r'\sigma w',r'\bm{\sigma} w'),("w_+')","w')"),(r'\sigma_y w^*.\tag',r'\sigma_y w_+^*.\tag'))
line(535,lambda t:t.replace("w'^*","w_-'^*"))
line(539,lambda t:t.replace("w'^*","w_+'^*"))
line(541,lambda t:t.replace("w'^* w'^*","w_-'^* w_+'^*"))
edit(357,(r'\sigma',r'\bm{\sigma}'),(r'\mu_0^2 \frac{7}',r'\mu_0^2 (\tfrac{7}'))
edit(358,(r'\hat{\mathbf{p}}_l',r'\hat{\bm{\mu}}_l'))
edit(359,(r'\hat{\mu}_s',r'\hat{\bm{\mu}}_s'),(r'\hat{\mu}^2',r'\hat{\bm{\mu}}^2'),(r'\hat{S}',r'\hat{\mathbf{S}}'))
line(604,r'\[\overline{\mathbf{p}^4}=\overline{\left(E+\frac1r\right)^2}+4\pi|\psi(0)|^2+\int\int_0^\infty\frac{\partial |\psi|^2}{\partial r}\dd r\,\dd o.\]')
edit(360,(r'\hat{p}',r'\hat{\mathbf{p}}'),(r'\Delta ',r'\nabla^2 '),(r'\partial \mathbf{r}',r'\partial r'),(r'(+1) r^{-3}',r'(+1) \overline{r^{-3}}'))
page(360,lambda t:re.sub(r'\\bar\{r\}\^\{-(\d)\}',r'\\overline{r^{-\1}}',t))
edit(361,('^1S_1','^3S_1'),('-i ',r'-\ii '),('-i(',r'-\ii('))
edit(362,('-it',r'-\ii t'),('(-i)',r'(-\ii)'))
after(656,graph("85.6",r"""
\foreach \x/\a/\b/\c/\d in {0/1/2/3/4,3/1/4/2/3,6/1/3/2/4}{
 \begin{scope}[xshift=\x cm]
  \foreach \k/\u/\v/\pos in {1/0/1.25/above,2/1.25/1.25/above,3/0/0/below,4/1.25/0/below}
   \node[circle,draw=BodyBlue,inner sep=1.55pt,thick,label=\pos:\k] (v\k) at (\u,\v) {};
  \draw[virtual] (v\a)--(v\b) (v\c)--(v\d);
 \end{scope}}"""))
line(659,lambda t:align(t.replace(r'S(\mathbf{r})','S(r)').replace(r'E_i(\mathbf{r}_2',r'E_l(\mathbf{r}_2'),r' \times '))
edit(363,(r'\hat{E}',r'\hat{\mathbf{E}}'),(r'\hat{A}',r'\hat{\mathbf{A}}'),('= i ',r'= \ii '))
edit(364,(r'e^{-\omega t}',r'\e^{-\omega t}'),(' i ',r' \ii '),('-i ',r'-\ii '))
edit(365,(r'S(\mathbf{r})','S(r)'),(r'U(\mathbf{r})','U(r)'),('-itU',r'-\ii tU'),(r'i\Omega',r'\ii\Omega'),(r'{2}i \int',r'{2}\ii \int'))
edit(366,(r'\omega \ll c/r',r'\omega \lesssim c/r'),(r'\omega \gg \omega_0',r'\omega \gtrsim \omega_0'),(r'e^{2\ii',r'\e^{2\ii'),(r'\e^{i|',r'\e^{\ii|'))
page(366,lambda t:re.sub(r'([236])i}',r'\1\\ii}',t))
save()
