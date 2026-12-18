from base import *
line(13,r"""\[\left.\begin{aligned}\xi^{1'}&=\alpha\xi^1+\beta\xi^2,\\ \xi^{2'}&=\gamma\xi^1+\delta\xi^2.\end{aligned}\right\}\tag{17.1}\]""")
edit(77,(r'\eta^\alpha',r'\eta^{\dot\alpha}'))
line(37,r"""\[\eta^{\dot1\prime}=\alpha^*\eta^{\dot1}+\beta^*\eta^{\dot2},\quad \eta^{\dot2\prime}=\gamma^*\eta^{\dot1}+\delta^*\eta^{\dot2}.\tag{17.8}\]""")
line(39,r'\[\eta_{\dot1}=\eta^{\dot2},\quad\eta_{\dot2}=-\eta^{\dot1}.\tag{17.9}\]')
edit(78,(r'\eta_\alpha',r'\eta_{\dot\alpha}'),(r'\eta_i',r'\eta_{\dot1}'),(r'\eta_{\frac{1}{2}}',r'\eta_{\dot2}'),(r'\zeta^{\alpha\beta}',r'\zeta^{\alpha\dot\beta}'),(r'\zeta^{\beta\alpha}',r'\zeta^{\dot\beta\alpha}'),(r'\eta^{\alpha\beta}',r'\eta^{\dot\alpha\dot\beta}'),(r'\eta^\beta',r'\eta^{\dot\beta}'),(r'\eta^\alpha H^\beta',r'\eta^{\dot\alpha} H^{\dot\beta}'),(r'\beta_',r'\dot\beta_'))
edit(79,('proper Lorentz group. and','proper Lorentz group, and'),(r'components $\psi^{\alpha\beta}$',r'components $\psi^\alpha{}_\beta$'),(r'\xi',r'\zeta'),(r'\alpha\beta',r'\alpha\dot\beta'),(r'\gamma\beta',r'\gamma\dot\beta'),('ia^2',r'\ii a^2'),('}i(',r'}\ii('))
page(79,lambda t:re.sub(r'(\\zeta[_^]\{[12])([12])',r'\1\\dot\2',t))
edit(80,(r'\xi^{\alpha\beta}',r'\zeta^{\alpha\dot\beta}'),(r"\eta^{\beta'}",r"\eta^{\dot\beta\prime}"),(r')^\beta',r')^{\dot\beta}'),(r'\eta^\beta',r'\eta^{\dot\beta}'),(r'\eta^{\bullet}_\alpha',r"\eta'_{\dot\alpha}"),(r'B^{*-1})_\alpha',r'B^{*-1})_{\dot\alpha}'),(r"$\xi' = B\xi B^+",r"$\zeta' = B\zeta B^+"),(r' -i \\ i &',r' -\ii \\ \ii &'))
edit(80,("symbolized by $\\xi$","symbolized by $\\zeta$"))
for n in [90,92,102]:line(n,lambda t:t.replace(r'\xi',r'\zeta'))
edit(81,(r'\tan \phi',r'\tanh \phi'),('B = e^',r'B = \e^'))
page(81,lambda t:movenote(t,'to the velocity $V$ by','The metric'))
edit(82,('in QM)',r'in \emph{QM})'))
edit(83,(r'\eta^\alpha',r'\eta^{\dot\alpha}'),(r'\eta_\alpha',r'\eta_{\dot\alpha}'),(r'\eta_1',r'\eta_{\dot1}'),(r'\eta_2',r'\eta_{\dot2}'),('(17.5))','(17.5)'))
edit(84,(r'\eta^*$',r'\eta_{\dot\alpha}^*$'),(r'\xi^{\dot{\alpha}*}',r'\xi^{\alpha*}'),(r'\xi^{\alpha\dot{\beta}}',r'\zeta^{\alpha\dot{\beta}}'))
edit(85,(r'\zeta^{\alpha\beta}',r'\zeta^{\alpha\dot\beta}'),(r'\zeta_{\alpha\beta}',r'\zeta_{\dot\alpha\beta}'),(r'\mathbf{H}^\beta',r'H^{\dot\beta}'),(r'\eta^\beta',r'\eta^{\dot\beta}'),(r'\eta_\alpha \mathbf{H}_\beta + \eta_\beta \mathbf{H}_\alpha',r'\eta_{\dot\alpha}H_{\dot\beta}+\eta_{\dot\beta}H_{\dot\alpha}'))
for i in [85,86]:page(i,lambda t:t.replace(r'\eta_{\alpha\beta}',r'\eta_{\dot\alpha\dot\beta}'))
edit(86,(r'\eta_{22}',r'\eta_{\dot2\dot2}'),(r'\eta_{11}',r'\eta_{\dot1\dot1}'),(r'\eta_{12}',r'\eta_{\dot1\dot2}'),('}i(',r'}\ii('))
line(224,r'\[\zeta^{\alpha\beta\ldots\dot\gamma\dot\delta\ldots}\rightarrow\pm\zeta_{\dot\alpha\dot\beta\ldots\gamma\delta\ldots}.\tag{1}\]')
line(228,r'''\[\zeta^{\overbrace{\scriptstyle\alpha\beta\ldots}^{k}\,\overbrace{\scriptstyle\dot\gamma\dot\delta\ldots}^{l}}
\rightarrow(-1)^{\frac12(k-l)}
\chi_{\underbrace{\scriptstyle\dot\alpha\dot\beta\ldots}_{k}\,\underbrace{\scriptstyle\gamma\delta\ldots}_{l}}.\tag{2}\]''')

edit(87,(r'\eta_\alpha',r'\eta_{\dot\alpha}'),(r'\eta_\beta',r'\eta_{\dot\beta}'),(r'\alpha\beta',r'\alpha\dot\beta'),(r'\beta\alpha',r'\dot\beta\alpha'),(r'\gamma\beta',r'\gamma\dot\beta'),(r'\delta_\gamma',r'\delta_\gamma^\alpha'))
page(87,lambda t:re.sub(r'(\\hat\{p\}[_^]\{[12])([12])',r'\1\\dot\2',t))
edit(88,(r'\eta_\alpha',r'\eta_{\dot\alpha}'),(r'\eta_1',r'\eta_{\dot1}'),(r'\eta_2',r'\eta_{\dot2}'),(r'^{\alpha\beta}',r'^{\dot\alpha\beta}'),(r'p}_{\alpha\beta}',r'p}_{\alpha\dot\beta}'),(r'-i \\ i &',r'-\ii \\ \ii &'),('i e_{ikl}',r'\ii e_{ikl}'))
edit(89,(r'\eta_{\alpha}',r'\eta_{\dot\alpha}'))
for i in [88,89]:page(i,lambda t:t.replace(r'i\xi',r'\ii \xi'))
edit(91,(r'matrices $\gamma$ are anti',r'matrices $\bm{\gamma}$ are anti'),(r'\gamma^+ = -\gamma',r'\bm{\gamma}^+ = -\bm{\gamma}'),(r'\hat{p} \cdot \tilde{\gamma}',r'\hat{\mathbf p} \cdot \tilde{\bm{\gamma}}'),(r'\gamma\gamma^0 = -\gamma^0\gamma',r'\bm{\gamma}\gamma^0 = -\gamma^0\bm{\gamma}'),(r'changing $\hat{p}$ into $-\hat{p}$',r'changing $\hat{\mathbf p}$ into $-\hat{\mathbf p}$'),(r'\hat{p} \cdot \gamma',r'\hat{\mathbf p} \cdot \bm{\gamma}'),(r'and $\gamma$ anticommute',r'and $\bm{\gamma}$ anticommute'))
def bold(t,*args):
 return re.sub(r'(?<!\\bm\{)\\('+'|'.join(args)+r')(?![a-zA-Z_^])',r'\\bm{\\\1}',t)
edit(92,(r'\gamma^0\gamma\psi',r'\gamma^0\bm{\gamma}\psi'),(r'\gamma^0\gamma,',r'\gamma^0\bm{\gamma},'))
page(92,lambda t:bold(t,'alpha'))
edit(93,(r'\hat{p} \cdot',r'\hat{\mathbf p} \cdot'),('in a three-dimensional spin operator','is a three-dimensional spin operator'))
page(93,lambda t:bold(t,'Sigma','gamma','alpha','sigma'))
edit(94,(r'\boldsymbol{\delta V}',r'\delta\mathbf V'),(r'\boldsymbol{\delta \theta}',r'\delta\bm\theta'),(r'\boldsymbol{\delta \varepsilon}',r'\delta\varepsilon'),(r'\bm{\sigma}^{\mu\nu}',r'\sigma^{\mu\nu}'))
edit(97,(r'\gamma^0\gamma$',r'\gamma^0\bm{\gamma}$'),('ie^{',r'\ii e^{'))
page(97,lambda t:bold(t,'alpha'))
edit(98,('u_p e^{ipx}',r'u_p \e^{-\ii px}'))
page(98,lambda t:bold(t,'gamma'))
line(513,r"""\[u_p=\begin{pmatrix}\sqrt{\varepsilon+m}\,w\\\sqrt{\varepsilon-m}\,(\mathbf n\cdot\bm{\sigma})w\end{pmatrix},\qquad
u_{-p}=\begin{pmatrix}\sqrt{\varepsilon-m}\,(\mathbf n\cdot\bm{\sigma})w'\\\sqrt{\varepsilon+m}\,w'\end{pmatrix};\tag{23.9}\]""")
edit(100,(r'0 \\ w \end',r"0 \\ w' \end"),(r'\sqrt{(2m)}',r'\sqrt{2m}'))
page(100,lambda t:bold(t,'alpha','Sigma'))


edit(101,(r'\gamma^+',r'\bm{\gamma}^+'),('U = e^',r'U = \e^'),(r'2\sigma i ',r'2\sigma\ii '))
page(101,lambda t:bold(t,'alpha','gamma','Sigma').replace(r' \sigma &',r' \bm{\sigma} &').replace(r'& \sigma ',r'& \bm{\sigma} '))
line(571,lambda t:t.replace(r'\begin{aligned}',r'\left.\begin{aligned}').replace(r'= \left. ',r'= ').replace(r' \right\}',r'').replace(r'\end{aligned}',r'\end{aligned}\right\}').replace(r' \\ \sqrt',r' \\[5pt] \sqrt').replace(r' \\ \Omega',r' \\[5pt] \Omega'))
edit(102,(r'$\dot{p}$',r'$p$'))
page(102,lambda t:movenote(t,'therefore of the momentum','In this section'))
line(596,lambda t:t.replace(r'\mathbf{r}','r'))
edit(103,(r'\mathbf{r}/\mathbf{r}',r'\mathbf{r}/r'),(r'\mathbf{m}','m'),(r'\Delta +',r'\nabla^2 +'),(r'\hat{s}',r'\hat{\mathbf s}'),(r'\hat{l}',r'\hat{\mathbf l}'))
edit(104,("i^{l'-1}",r"\ii^{l'-l}"))
line(609,r"""\[\psi_{pjlm}=\frac{1}{\sqrt{2\varepsilon}}\begin{pmatrix}
\sqrt{\varepsilon+m}\,R_{pl}\Omega_{jlm}\\
-\sqrt{\varepsilon-m}\,R_{pl'}\Omega_{jl'm}
\end{pmatrix},\qquad l'=2j-l.\tag{24.10}\]""")
line(627,r"""\[\psi_{pjlm}(\mathbf p')=\delta(p'-p)\frac{(2\pi)^2}{p\sqrt{2\varepsilon}}
\begin{pmatrix}
\sqrt{\varepsilon+m}\,\ii^{-l}\Omega_{jlm}(\mathbf p'/p')\\
\sqrt{\varepsilon-m}\,\ii^{-l'}\Omega_{jl'm}(\mathbf p'/p')
\end{pmatrix}.\tag{24.13}\]""")
edit(105,(r'\hat{\hat{\psi}}',r'\hat{\bar{\psi}}'),(r'\sigma}^-',r'\sigma}'),(' i^{-l}',r' \ii^{-l}'))
edit(106,(r'\bar{\psi}_{-\mathbf{p}',r'\bar{\psi}_{-p'),(r'\mathbf{u}',r'u'),(r'\sigma}^-',r'\sigma}'),(r'- \hat{b}_{\mathbf{p}\sigma}^+ \hat{b}_{\mathbf{p}\sigma}',r'- \hat{b}_{\mathbf{p}\sigma} \hat{b}_{\mathbf{p}\sigma}^+'))
edit(107,(r'\hat{\psi} \gamma',r'\hat{\bar{\psi}} \gamma'))
edit(108,(r'\hat{a}_{p\sigma}',r'\hat{a}_{\mathbf{p}\sigma}'),(r'\hat{b}_{p\sigma}',r'\hat{b}_{\mathbf{p}\sigma}'))


edit(109,(r'\psi^{**}',r'\psi_{-p}^*'))
line(725,r'\[C:\quad \xi^\alpha\rightarrow-\ii\eta^{\dot\alpha*},\qquad\eta_{\dot\alpha}\rightarrow-\ii\xi_\alpha^*,\tag{26.7a}\]')
line(727,r'\[C:\quad \xi_\alpha\rightarrow-\ii\eta_{\dot\alpha}^*,\qquad\eta^{\dot\alpha}\rightarrow-\ii\xi^{\alpha*}.\tag{26.7b}\]')
edit(110,(r'\sigma_y \sigma^* = -\sigma_y \sigma_y',r'\sigma_y\bm{\sigma}^*=-\bm{\sigma}\sigma_y'),(r'\hat{b}_{p\sigma}',r'\hat{b}_{\mathbf p\sigma}'))
edit(111,(r'\mathbf{R}',r'\mathbf{r}'),(r'\tilde{\gamma} \cdot',r'\tilde{\bm{\gamma}} \cdot'),(r'\gamma \cdot',r'\bm{\gamma} \cdot'),(r'\tilde{\gamma} = -\gamma U_T',r'\tilde{\bm{\gamma}} = -\bm{\gamma} U_T'),(r'\eta_\alpha',r'\eta_{\dot\alpha}'),(r'\eta^{\alpha*}',r'\eta^{\dot\alpha*}'))
line(766,r'\[T:\quad \xi_\alpha\rightarrow\ii\xi^{\alpha*},\quad\eta^{\dot\alpha}\rightarrow-\ii\eta_{\dot\alpha}^*.\tag{26.15b}\]')
edit(112,(r'\eta_\alpha',r'\eta_{\dot\alpha}'),(r'matrix $U_C$ in the new',r"matrix $U_C'$ in the new"),(r"' = U_C\bar",r"' = U_C'\bar"),(r'\[U_C = UU_C',r"\[U_C' = UU_C"),(r"\psi'^*\gamma^0",r"\psi'^{*}\gamma^{0\prime}"))
edit(113,(r'U_C \hat{\psi}',r'U_C \hat{\bar{\psi}}'),(r'U_T \hat{\psi}',r'U_T \hat{\bar{\psi}}'),('matrix $U_C$ in the Majorana',"matrix $U_C'$ in the Majorana"),(r"\psi'*",r'\psi^{\prime *}'),(r'\Phi^{(1)}\Phi',r'\Phi_\alpha^{(1)}\Phi'),('Berestetskiï',r'Berestetski\u{\i}'))
edit(114,(r'\eta_\alpha',r'\eta_{\dot\alpha}'),(r'\eta^{c\alpha*}',r'\eta^{c\dot\alpha*}'),(r'\hat{\eta}^{\alpha+}',r'\hat{\eta}^{\dot\alpha+}'),(r'\hat{\eta}_\alpha',r'\hat{\eta}_{\dot\alpha}'))
edit(116,(r'(\alpha, i\Sigma)',r'(\bm{\alpha},\ii\bm{\Sigma})'))
hp=r'\hat{\psi}'
hb=r'\hat{\bar{\psi}}'
line(888,lambda t:t.replace(hp+'^C',hb+'^C').replace('U^','U_C^'))
line(890,r'\[\hat{\psi}^C=U_C\hat{\bar{\psi}},\quad\hat{\bar{\psi}}^C=U_C^+\hat{\psi},\tag{28.3}\]')
line(892,lambda t:t.replace('U^','U_C^').replace(hp+'_a^C',hb+'_a^C').replace(hp+'_b ',hb+'_b ').replace(hp+'_b,',hb+'_b,').replace(hp+'_b.',hb+'_b.'))
line(893,lambda t:t.replace(hp,hb,1))
line(894,lambda t:t.replace(hp+'_a^C',hb+'_a^C').replace(hp+'_b ',hb+'_b '))
line(898,lambda t:t.replace(hp+'_a',hb+'_a'))
edit(118,(r'\hat{\hat{\psi}}_a \hat{\hat{\psi}}_b',hb+'_a '+hp+'_b'),(r'\hat{\hat{\psi}}',hb),(r'\hat{T}_{ab}^\nu',r'\hat{T}_{ab}^{\mu\nu}'))
edit(119,(r'\delta_{ii}',r'\delta_{il}'))
line(951,r'\solution We use the notation')
line(954,lambda t:re.sub('4J_([A-Z]) &=',r"4J'_\1 &=",t))
edit(120,(r'\sigma_{',r'\bm{\sigma}_{'))


for i in range(121,125):
 page(i,lambda t:bold(t.replace(r'\xi',r'\bm{\zeta}').replace(r'\bar{s}',r'\bar{\mathbf{s}}'),'Sigma','sigma').replace(r'\gamma \cdot',r'\bm{\gamma} \cdot').replace(r'^5 \gamma)',r'^5 \bm{\gamma})').replace(r'^5\gamma)',r'^5\bm{\gamma})').replace(r')\gamma]',r')\bm{\gamma}]').replace('U^*','U_C^*'))
page(122,lambda t:re.sub(r'\\zeta(?!_\{\\parallel)',r'\\bm{\\zeta}',t))
edit(122,(r'\bar{\mathbf{s}}_{\parallel}',r'\bar{s}_{\parallel}'))
line(1086,r"""The definition (20.1) of the operators $\hat p^{\alpha\dot\beta}$ shows that $\hat p^{\alpha\dot\beta*}=-\hat p^{\dot\alpha\beta}$. The complex conjugate spinor $\eta^*$ therefore satisfies the equations $\hat p^{\dot\alpha\beta}\eta_{\dot\beta}^*=0$, or, equivalently,""")
edit(126,(r'\hat{p}^{\alpha\beta}\eta_{\beta}',r'\hat{p}^{\alpha\dot\beta}\eta_{\dot\beta}'),(r'\hat{p}_{\alpha\beta}',r'\hat{p}_{\dot\alpha\beta}'),(r'\eta^{\beta*}',r'\eta^{\dot\beta*}'))
edit(127,(r'\mathbf{u}_{\pm p}',r'u_{\pm p}'))
edit(128,(r'\rho_{\alpha\beta} = u_{\alpha} u_{\beta}^*',r'\rho_{\dot\alpha\beta}=u_{\dot\alpha}u_{\dot\beta}^*'))
for i in (129,130,131):
 page(i,lambda t:t.replace(r'\xi^{\alpha\beta\gamma}',r'\xi^{\alpha\dot\beta\dot\gamma}').replace(r'\eta_{\alpha\beta\gamma}',r'\eta_{\dot\alpha\beta\gamma}').replace(r'\chi_{\alpha\beta\gamma}',r'\chi_{\dot\alpha\dot\beta\dot\gamma}'))
edit(129,(r'\hat{p}_{\alpha\beta} \xi^{\alpha\beta\dot{\gamma}}',r'\hat{p}_{\alpha\dot\beta}\xi^{\alpha\dot\beta\dot\gamma}'))
line(1162,r'''\[\left.\begin{aligned}
\hat p^{\delta\dot\gamma}\eta_{\alpha\delta}^{\dot\beta}&=m\xi_{\alpha}^{\dot\beta\dot\gamma},\\
\hat p_{\delta\dot\gamma}\xi_{\alpha}^{\dot\beta\dot\gamma}&=m\eta_{\alpha\delta}^{\dot\beta}.
\end{aligned}\right\}\tag{31.2}\]''')
edit(130,(r'\hat{p}^{\alpha\delta} \eta_\delta',r'\hat p^{\alpha\dot\delta}\eta_{\dot\delta}'),(r'\hat{p}_{\alpha\delta} \xi_{\beta\gamma}',r'\hat p_{\dot\alpha\delta}\xi_{\dot\beta\dot\gamma}'),(r'indices $\alpha\beta$',r'indices $\alpha\dot\beta$'),(r'quantities $\psi_\mu^\gamma$',r'quantities $\psi_\mu^{\dot\gamma}$'),(r'\eta^{\beta\alpha\gamma}',r'\eta^{\dot\beta\alpha\gamma}'),(r"in $\beta$, $\gamma$ or",r"in $\dot\beta$, $\dot\gamma$ or"))
page(130,lambda t:movenote(t,'for a particle with spin $3/2$.','See the paper').rstrip()+'\n')
edit(131,(r'\eta^{\alpha\beta\gamma}',r'\eta^{\dot\alpha\beta\gamma}'),(r'indices $\beta\gamma$ or',r'indices $\dot\beta\dot\gamma$ or'))

save()
