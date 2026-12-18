from graph import *
line(22,lambda t:t.replace(r'\hat{H}_0',r'\hat{H}t'))
edit(298,(r'i\hat{\Phi}',r'\ii\dot{\Phi}'))
for n in (297,298,299,300):page(n,lambda t:re.sub(r'(?<![A-Za-z_\\])i(?= \\int| \\dot| \\partial|e |\)|\\delta)',r'\\ii ',t))
edit(301,('i\\langle',r'\ii\langle'))
edit(302,(r'\hat{\psi}\gamma',r'\hat{\bar{\psi}}\gamma'),(r'\quad \hat{\psi} =',r'\quad \hat{\bar{\psi}} ='))
line(102,graph('73.8',r"""
% Each of the four Wick contractions is drawn with the same eight operators.
\newcommand{\contractions}[4]{%
 \node (a) at (0,0) {$a_3$};
 \node (b) at (.34,0) {$a_4$};
 \node at (.57,0) {$( $};
 \node (c) at (.79,0) {$\bar\psi$};
 \node at (1.12,0) {$\gamma^\mu$};
 \node (d) at (1.47,0) {$\psi$};
 \node at (1.78,0) {$)($};
 \node (e) at (2.06,0) {$\bar\psi'$};
 \node at (2.43,0) {$\gamma^\nu$};
 \node (f) at (2.82,0) {$\psi'$};
 \node at (3.11,0) {$)$};
 \node (g) at (3.4,0) {$a_2^+$};
 \node (h) at (3.88,0) {$a_1^+$};
 \foreach \x/\y in {#1/c,d/#2}{
  \draw[BodyBlue,semithick] (\x.center) ++(0,.25) -- ++(0,.13) -| ($(\y.center)+(0,.25)$);}
 \foreach \x/\y in {#3/e,f/#4}{
  \draw[FieldTeal,semithick] (\x.center) ++(0,-.2) -- ++(0,-.13) -| ($(\y.center)+(0,-.2)$);}
}
\node[left] at (-.25,0) {$(73.5)={}$};
\contractions{b}{g}{a}{h}
\node at (4.38,0) {$+$};
\begin{scope}[xshift=4.86cm]\contractions{a}{h}{b}{g}\end{scope}
\node at (-.49,-1.03) {$+$};
\begin{scope}[yshift=-1.03cm]\contractions{a}{g}{b}{h}\end{scope}
\node at (4.38,-1.03) {$+$};
\begin{scope}[xshift=4.86cm,yshift=-1.03cm]\contractions{b}{h}{a}{g}\end{scope}
\node at (9.07,-1.03) {$,$};""",'inner sep=0pt,font=\\normalsize'))
line(104,lambda t:align(t,' - '))
after(119,graph('73.13',r'\exchangegraph{p_3}{p_1}{p_4}{p_2}{k}',prefix=r'e^2(\bar u_4\gamma^\mu u_2)D_{\mu\nu}(k)(\bar u_3\gamma^\nu u_1) = \quad '))
after(122,graph('73.14',r"\exchangegraph{p_4}{p_1}{p_3}{p_2}{k'}",prefix=r"e^2(\bar u_4\gamma^\mu u_1)D_{\mu\nu}(k')(\bar u_3\gamma^\nu u_2) = \quad "))
edit(303,(r'} - \\ &\quad -',r'} \\ &\quad {}-'),('= ie^',r'= \ii e^'),('x-i(',r'x-\ii('))
edit(304,(r'and $\hat{\psi}$ created',r'and $\hat{\bar{\psi}}$ created'),('-iD',r'-\ii D'),('(-ie)',r'(-\ii e)'),('$iM',r'$\ii M'))
line(136,lambda t:align(t,' + '))
after(137,graph('73.16',r"""
\exchangegraph{p'_-}{p_-}{-p_+}{-p'_+}{p_- - p'_-}
\begin{scope}[xshift=5.15cm]
  \exchangegraph{-p_+}{p_-}{p'_-}{-p'_+}{p_-+p_+}
\end{scope}"""))
after(145,graph('73.17',r'\exchangegraph{p^{(e)\prime}}{p^{(e)}}{p^{(\mu)\prime}}{p^{(\mu)}}{k}'))
after(156,graph('73.19',r"""
\draw[fermion] (1,-.78) node[below] {$p_1$} -- (0,0);
\draw[fermion] (0,0) -- (-1,-.78) node[below] {$p_2$};
\draw[photon] (0,0) -- node[right=2pt] {$k$} (0,1.05);"""))
edit(306,(r'(\hat{\psi}',r'(\hat{\bar{\psi}}'),(r'\hat{j}^{(\mu)}(x)\hat{j}^{(\nu)}',r'\hat{j}^\mu(x)\hat{j}^\nu'),(r'and $\hat{\psi}(x)$',r'and $\hat{\bar{\psi}}(x)$'),('-ie ',r'-\ii e '),('[-i(',r'[-\ii('))
line(174,graph('74.2',r"""
\node[left] at (-.35,0) {$(74.1) = {}$};
\foreach \shift in {0,2.55}{
 \begin{scope}[xshift=\shift cm]
 \node at (0,0) {$c_2$};
 \node at (.45,0) {$A_\mu$};
 \node at (.96,0) {$A'_\nu$};
 \node at (1.43,0) {$c_1^+$};
 \end{scope}}
\node at (2,0) {$+$};
\draw[FieldTeal] (0,-.21)--++(0,-.12)-|(.45,-.21) (.96,-.21)--++(0,-.12)-|(1.43,-.21)
 (2.55,-.21)--++(0,-.12)-|(3.51,-.21);
\draw[BodyBlue] (3,.25)--++(0,.12)-|(3.98,.25);
\node[right] at (-.7,-.8) {$= A_{2\mu}^* A'_{1\nu}+A_{1\mu} A_{2\nu}^{*\prime},$};""",'font=\\normalsize'))
line(180,graph('74.4',r"""
\node[left] at (-.33,0) {$(74.3) = {}$};
\foreach \shift in {0,4.52}{
 \begin{scope}[xshift=\shift cm]
 \node at (0,0) {$a_2$};
 \node at (1.01,0) {$(\bar\psi\gamma^\mu\psi)$};
 \node at (2.42,0) {$(\bar\psi'\gamma^\nu\psi')$};
 \node at (3.52,0) {$a_1^+$};
 \end{scope}}
\node at (4.02,0) {$+$};
\node at (8.37,0) {$.$};
\draw[FieldTeal] (0,-.21)--++(0,-.12)-|(.64,-.21)
 (2.8,-.21)--++(0,-.12)-|(3.52,-.21)
 (4.52,-.21)--++(0,-.12)-|(6.56,-.21);
\draw[BodyBlue] (5.88,.25)--++(0,.12)-|(8.04,.25);""",'font=\\normalsize,inner sep=0pt'))
line(179,lambda t:t.split('These may')[0]+r"""These may be $\hat{\bar{\psi}}'$, $\hat{\psi}$ or $\hat{\psi}'$, $\hat{\bar{\psi}}$ (but not $\hat{\psi}$, $\hat{\bar{\psi}}$ or $\hat{\psi}'$, $\hat{\bar{\psi}}'$; the creation"""+t.split('; the creation')[1])
line(182,r'\[\left. \begin{aligned} \{\hat{a}_{\mathbf p}, \hat{\psi}\}_+ &= \{\hat{a}_{\mathbf p}^+, \hat{\bar{\psi}}\}_+ = 0, \\ \{\hat{a}_{\mathbf p}, \hat{\bar{\psi}}\}_+ &= \bar{\psi}_{\mathbf p}, \quad \{\hat{a}_{\mathbf p}^+, \hat{\psi}\}_+ = \psi_{\mathbf p}. \end{aligned} \right\}\tag{74.5}\]')
edit(307,(r"\gamma'\psi'",r"\gamma^\nu\psi'"),(r"\gamma'\hat",r"\gamma^\nu\hat"),(r'\hat{a}_2\hat{\psi}',r'\hat{a}_2\hat{\bar{\psi}}'),(r"(\hat{\psi}'\gamma^\nu\psi')",r"(\hat{\bar{\psi}}'\gamma^\nu\psi'_1)"),(r'(\hat{\psi}\gamma^\mu\psi_1)',r'(\hat{\bar{\psi}}\gamma^\mu\psi_1)'),(r'\hat{a}_p',r'\hat{a}_{\mathbf p}'))
edit(308,(r"(\hat{\psi}' \gamma^\nu \psi')",r"(\hat{\bar{\psi}}' \gamma^\nu \psi'_1)"),(r'(\hat{\psi} \gamma^\mu \psi_1)',r'(\hat{\bar{\psi}} \gamma^\mu \psi_1)'),(r'\hat{\psi}_k',r'\hat{\bar{\psi}}_k'),(r'and $\hat{\psi}$ anticommute',r'and $\hat{\bar{\psi}}$ anticommute'),(r'= \hat{\psi} \gamma',r'= \hat{\bar{\psi}} \gamma'),('-i ',r'-\ii '),(' i \\bar',r' \ii \bar'),('-ie^2',r'-\ii e^2'))
after(210,graph('74.14',r"""
\node[left] at (-2.22,0) {$4\pi e^2\bar u_2(\gamma e_2^*)G(f)(\gamma e_1)u_1 = {}$};
\draw[fermion] (1.87,-.98) node[below] {$p_1$} -- (.88,0);
\draw[photon] (1.87,.98) node[above] {$k_1$} -- (.88,0);
\draw[fermion] (.88,0)--node[below=3pt] {$f=p_1+k_1$} (-.88,0);
\draw[fermion] (-.88,0)--(-1.87,-.98) node[below] {$p_2$};
\draw[photon] (-.88,0)--(-1.87,.98) node[above] {$k_2$};
\begin{scope}[yshift=-3.04cm]
\node[left] at (-2.22,0) {$4\pi e^2\bar u_2(\gamma e_1)G(f')(\gamma e_2^*)u_1 = {}$};
\draw[fermion] (1.33,-1.17) node[right] {$p_1$} -- (0,-.58);
\draw[photon] (0,-.58)--(-1.33,-1.17) node[left] {$k_2$};
\draw[fermion] (0,-.58)--node[right=3pt] {$f'=p_1-k_2$} (0,.58);
\draw[fermion] (0,.58)--(-1.33,1.17) node[left] {$p_2$};
\draw[photon] (1.33,1.17) node[right] {$k_1$} -- (0,.58);
\end{scope}""",'font=\\normalsize'))
edit(309,(r'\gamma e^*',r'\gamma e_2^*'),(r'\sqrt{(4\pi)e}',r'\sqrt{4\pi}\,e'),(r'\sqrt{(4\pi)e^*}',r'\sqrt{4\pi}\,e^*'),('$iG',r'$\ii G'))
for n in (310,312):
 page(n,lambda t:t.replace(r'\sum_p',r'\sum_{\mathbf{p}}').replace('_{pi}',r'_{\mathbf p i}').replace('_{pk}',r'_{\mathbf p k}').replace('_{-p,',r'_{-\mathbf p,').replace(r'_{\pm p}',r'_{\pm\mathbf p}').replace('}_p',r'}_{\mathbf p}').replace(r'i \sum_',r'\ii \sum_'))
edit(311,('_{il} G_{ik}','_{il} G_{lk}'))
after(268,graph('75.14',r"""
\draw[contour,flow] (-3,0)--(-2,0);
\draw[contour] (-2,0) arc (180:360:.32);
\draw[contour,flow=.78] (-1.36,0)--(1.36,0);
\draw[contour] (1.36,0) arc (180:0:.32);
\draw[contour,flow] (2,0)--(3,0);
\fill (0,0) circle(1.6pt) node[below=2pt] {$0$};
\fill[ForceRed] (-1.68,0) circle(1.9pt) node[above=2pt] {$-\varepsilon$}
 (1.68,0) circle(1.9pt) node[below=2pt] {$+\varepsilon$};"""))
edit(312,(r'\pm\epsilon',r'\epsilon'))
after(278,graph('75.16',r"""
\draw[contour,flow] (-3,0)--(0,0);
\draw[contour,flow] (0,0)--(3,0);
\fill (0,0) circle(1.6pt) node[below=2pt] {$0$};
\fill[ForceRed] (-2,.34) circle(1.9pt) node[above=2pt] {$-\varepsilon+\ii0$}
 (2,-.34) circle(1.9pt) node[below=2pt] {$+\varepsilon-\ii0$};"""))
edit(314,(r'\mathbf{A}_',r'A_'))
for n in [314,315,316]:page(n,lambda t:t.replace('D^{(i)}','D^{(l)}').replace(r'\pi i',r'\pi \ii').replace(r'\cdot \xi',r'\cdot \bm{\xi}'))
edit(315,(r'\sum_i',r'\sum_\alpha'))
edit(316,(r'ik \cdot',r'\ii\mathbf{k} \cdot'))
edit(318,('i|\\omega',r'\ii|\omega'),(r'in \S{}73 and 74',r'in \S{}\S{}73 and 74'))
for n in (310,313,314,318):page(n,lambda t:re.sub(r'(?<![a-zA-Z\\])i(?= *\\(?:langle|left))',r'\\ii ',t))
line(414,lambda t:t.replace(r'\[',r'\[\begin{gathered}').replace(r'\times\]',r'\\'))
line(415,lambda t:t.replace(r'\[\times',r'{}\times').replace(r'\psi_1\}',r'\psi_1)').replace(r'T\{',r'T\{(').replace('-ie',r'-\ii e').replace(r'\tag',r'\end{gathered}\tag'))
edit(319,(r'\hat{e}',r'\hat{c}'))
edit(320,(r'\hat{\psi}, \hat{\psi}',r'\hat{\psi}, \hat{\bar{\psi}}'),(r'and $\hat{\psi}$ and the photon',r'and $\hat{\bar{\psi}}$ and the photon'),(r'$\hat{\psi}$ to the outgoing',r'$\hat{\bar{\psi}}$ to the outgoing'))
page(320,lambda t:t.replace('_p',r'_{\mathbf{p}}').replace('_{-p}',r'_{-\mathbf{p}}'))
line(445,graph('77.4',r"""
\foreach \name/\y in {a/0,b/-1.92,c/-3.84,d/-5.76}{
 \begin{scope}[yshift=\y cm]
 \node at (-1.25,0) {$(\mathrm{\name})$};
 \fieldpair\fieldgroup{3.28}0
 \node at (4.37,0) {$=$};
 \contractionline{1.30}{.34}{-.18}{-.4}
 \ifnum\pdfstrcmp{\name}{b}=0\relax\else
   \contractionline{2.94}{1.98}{-.18}{-.4}
 \fi
 \end{scope}
}
\draw[virtual] (0,.2)--(0,.42)-|(3.28,.2);
\draw[virtual] (1.64,-1.72)--(1.64,-1.5)-|(3.28,-1.72);
\draw[virtual] (0,-5.56)--(0,-5.34)-|(1.64,-5.56);
% (a) Vertex correction
\draw[fermion] (9.25,0)--(8,0);
\draw[fermion] (8,0)--(7,.82);
\draw[fermion] (7,.82)--(6,0);
\draw[fermion] (6,0)--(4.95,0);
\draw[virtual] (6,0)--(8,0) (7,.82)--(7,1.66);
% (b) Radiation during scattering
\draw[fermion] (9.25,-1.58)--(8,-1.58);
\draw[fermion] (8,-1.58)--(6,-1.58);
\draw[fermion] (6,-1.58)--(4.95,-1.58);
\draw[fermion] (9.25,-2.38)--(8,-2.38);
\draw[fermion] (8,-2.38)--(6.1,-2.38);
\draw[virtual] (6,-1.58)--(6,-.76) (8,-1.58)--(8,-2.38);
% (c) Three photon legs
\foreach \x in {6,7,8,9.25}{\draw[fermion] (\x,-3.84)--({\x-1},-3.84);}
\draw[electron] (8,-3.84)--(8.25,-3.84);
\foreach \x in {6,7,8}{\draw[virtual] (\x,-3.84)--(\x,-2.96);}
% (d) Self-energy
\draw[fermion] (9.25,-5.76)--(8,-5.76);
\draw[fermion] (8,-5.76)--(6.96,-5.76);
\draw[fermion] (6.96,-5.76) to[bend left=55] (5.76,-5.76);
\draw[virtual] (5.76,-5.76) to[bend left=55] (6.96,-5.76);
\draw[fermion] (5.76,-5.76)--(4.95,-5.76);
\draw[virtual] (8,-5.76)--(8,-4.87);
\draw[decorate,decoration={brace,amplitude=5pt}] (9.52,1.7)--(9.52,-6.32);""".replace(r'\ifnum\pdfstrcmp{\name}{b}=0\relax\else',r'\def\test{b}\ifx\name\test\else'),'font=\\normalsize'))
line(449,graph('77.5',r"""
\fieldpair
\contractionline{1.30}{.34}{.24}{.46}
\node at (2.7,0) {$=$};
\begin{scope}[yshift=-1.46cm]
\fieldpair
\contractionline{-.34}{1.98}{-.19}{-.4}
\node at (2.7,0) {$=$};
\end{scope}
\draw[decorate,decoration={brace,amplitude=5pt}] (3.12,.58)--(3.12,-2);
\draw[fermion] (6.62,-1.48)--(6.15,-.73);
\draw[fermion] (6.15,-.73)--(4.21,-.73);
\draw[fermion] (4.21,-.73)--(3.74,-1.48);
\draw[virtual] (4.21,-.73)--(3.74,.02) (6.15,-.73)--(6.62,.02);
""",'font=\\normalsize'))
edit(321,(r'from $\hat{\psi}$ to $\hat{\psi}$',r'from $\hat{\bar{\psi}}$ to $\hat{\psi}$'),(r'Then $\hat{\psi}$',r'Then $\hat{\bar{\psi}}$'),(r'\hat{b}_f^\dagger',r'\hat{b}_i^\dagger'),('-ie\\gamma',r'-\ii e\gamma'))
after(458,r'\['+file('loop77',r"""
\fieldpair
\contractionline{-.34}{1.98}{.24}{.46}
\contractionline{1.30}{.34}{-.18}{-.4}
\node at (2.86,0) {$=$};
\draw[virtual] (3.52,0)--(4.31,0) (5.65,0)--(6.44,0);
\draw[fermion] (4.31,0) to[bend right=54] (5.65,0);
\draw[fermion] (5.65,0) to[bend right=54] (4.31,0);""",'font=\\normalsize')+r'\]')
after(462,r'\['+file('chain77',r"""
\fieldpair
\node at (2.86,0) {$\cdots$};
\fieldgroup{4.08}0
\contractionline{-.34}{4.42}{.24}{.46}
\contractionline{1.30}{.34}{-.18}{-.4}
\contractionline{2.74}{1.98}{-.18}{-.4}
\contractionline{3.74}{2.98}{-.18}{-.4}
""",'font=\\normalsize')+r'\]')
edit(322,(r'\hat{\psi}^{\hat{a}}',r'\hat{\bar{\psi}}'),(r'($\hat{\psi}$ to the right',r'($\hat{\bar{\psi}}$ to the right'),(r'$\hat{\psi}\hat{\psi}$',r'$\hat{\bar{\psi}}\hat{\psi}$'),(r'in \S{}73 and 74',r'in \S{}\S{}73 and 74'))
line(480,r"\[\left.\begin{aligned} A^{(e)}(x)&=\int A^{(e)}(q)\e^{-\ii qx}\dd^4q/(2\pi)^4, \\ A^{(e)}(q)&=\int A^{(e)}(x)\e^{\ii qx}\dd^4x,\end{aligned}\right\}\tag{77.6}\]")
line(481,'')
edit(323,('e^{-iqx}',r'\e^{-\ii qx}'))
edit(324,('$iM',r'$\ii M'),('-ie',r'-\ii e'),('$iG',r'$\ii G'),('-iD',r'-\ii D'))
page(324,lambda t:re.sub(r'^\(\d\) ',r'\\item ',t.replace('(1) The',r'\begin{enumerate}[label=(\arabic*),leftmargin=2.1em,itemsep=.3em]'+'\n(1) The').replace('To clarify the last rule',r'\end{enumerate}'+'\nTo clarify the last rule'),flags=re.M))
after(538,graph('79.1',r"""
\draw[electron] (-1.22,0) -- node[below] {$p$} (1.22,0);
\foreach \s/\t in {-1/I,1/II}{
  \foreach \y in {-.68,0,.68}\draw[electron] (1.22*\s,0)--(2.33*\s,\y);
  \node[circle,draw=BodyBlue,fill=white,minimum size=8mm,thick] at (1.22*\s,0) {\t};}"""))
edit(328,('= i(2',r'= \ii(2'),(r'2\pi i ',r'2\pi\ii '))
after(588,graph('79.6',r"""
\foreach \x/\s/\t in {0/-1/I,4/1/II}{
  \begin{scope}[xshift=\x cm]
    \node at (0,0) {$\Pi_{\mathrm{\t}}$};
    \foreach \a in {90,162,234,306,378}{
      \draw[virtual] (\a:.56)--(\a:1.28);
      \draw[electron,flow=.62] (\a:.56)--({\a+72*\s}:.56);}
  \end{scope}}"""))
edit(330,('U_c','U_C'))
for i in [329,330]:
 page(i,lambda t:t.replace(r'\Pi_{II}',r'\Pi_{\mathrm{II}}').replace(r'\Pi_I',r'\Pi_{\mathrm{I}}').replace(r'\Pi_{I}',r'\Pi_{\mathrm{I}}'))
save()
