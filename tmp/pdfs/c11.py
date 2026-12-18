from graph import *

h=r'\hat{\psi}'
hb=r'\hat{\bar{\psi}}'
line(12,lambda t:t.replace(h,hb,1))
line(13,lambda t:t.replace(r'\hat{\hat{\psi}}',hb))
line(23,lambda t:t.replace(r'\int '+h+'(',r'\int '+hb+'('))
line(30,lambda t:t.replace(h,hb,1))
line(35,lambda t:t[:t.rindex(r'\\')]+t[t.rindex(r'\\'):].replace(h,hb))
line(52,lambda t:t.replace(h,hb))
line(126,lambda t:t.replace(h,hb,1))
for i in (472,473,474):
 page(i,lambda t:re.sub(r'(?<![a-zA-Z\\])T(?= A|A_| \\exp|\[|\$)',r'\\mathrm{T}',t))
def display(n,name,body,opts=''):
 after(n,r'\['+file(name,body,opts)+r'\]')
after(100,graph('103.8',r"""\photonbubble00
\node at (2.44,0) {$+$};
\qedloop{4.6}{.41}
\draw[virtual] (3.94,.41)--(5.26,.41) (3.17,-.43)--(6.03,-.43);
\node at (0,-.86) {(a)};
\node at (4.6,-.86) {(b)};"""))
vac=r"""\node at (0,0) {$\Bigg\{\,1+$};
\qedloop{1.28}0
\draw[virtual] (.62,0)--(1.94,0);
\node at (2.15,0) {$\Bigg\}$};"""
display(102,'numerator103',r'\draw[virtual] (-1.98,0)--(-.61,0);'+'\n'+vac+r"""
\node at (2.61,0) {$+$};
\photonbubble{4.78}0""")
display(104,'denominator103',vac)
display(106,'quotient103',r"""\draw[virtual] (-4.3,0)--(-2.85,0);
\node at (-2.34,0) {$+$};
\photonbubble00""")
after(115,graph('103.9',r"""\draw[photon,line width=1.65pt] (-6.7,0)--node[below=2pt] {$k$} (-8.25,0);
\node at (-6.1,0) {$\approx$};
\draw[photon] (-3.97,0)--node[below=2pt] {$k$} (-5.52,0);
\node at (-3.24,0) {$+$};
\draw[photon] (-.66,0)--node[below=2pt] {$k$} (-2.45,0);
\draw[photon] (2.45,0)--node[below=2pt] {$k$} (.66,0);
\qedloop00
\node at (0,.68) {$p+k$};
\node at (0,-.68) {$p$};"""))


after(122,graph('103.11',r"""\foreach \x in {-3.88,0,3.88}{
 \draw[virtual] (\x-1.72,0)--(\x-.83,0) (\x+.83,0)--(\x+1.72,0);}
\begin{scope}[xshift=-3.88cm]
 \draw[fermion] (-.83,0) to[bend left=52] (.83,0);
 \draw[fermion] (.83,0) to[bend left=12] (.34,-.44);
 \draw[fermion] (.34,-.44) to[bend left=65] (-.34,-.44);
 \draw[fermion] (-.34,-.44) to[bend left=12] (-.83,0);
 \draw[virtual] (-.34,-.44) to[bend left=62] (.34,-.44);
\end{scope}
\draw[fermion] (.83,0) to[bend left=52] (-.83,0);
\draw[fermion] (-.83,0) to[bend left=12] (-.34,.44);
\draw[fermion] (-.34,.44) to[bend left=65] (.34,.44);
\draw[fermion] (.34,.44) to[bend left=12] (.83,0);
\draw[virtual] (.34,.44) to[bend left=62] (-.34,.44);
\begin{scope}[xshift=3.88cm]
 \draw[fermion] (-.83,0)--(0,.76);
 \draw[fermion] (0,.76)--(.83,0);
 \draw[fermion] (.83,0)--(0,-.76);
 \draw[fermion] (0,-.76)--(-.83,0);
 \draw[virtual] (0,-.76)--(0,.76);
\end{scope}
\qedloop{-1.25}{-2}\qedloop{1.25}{-2}
\draw[virtual] (-3,-2)--(-1.91,-2) (-.59,-2)--(.59,-2) (1.91,-2)--(3,-2);"""))
display(124,'tadpole103',r"""\draw[virtual] (-1.92,0)--(-.87,0) (.87,0)--(1.92,0) (0,.84)--(0,1.53);
\draw[fermion] (-.87,0)--(.87,0);
\draw[fermion] (.87,0)--(0,.84);
\draw[fermion] (0,.84)--(-.87,0);
\draw[electron,flow=.89] (0,1.53)..controls (-1.23,2.99) and (1.23,2.99)..(0,1.53);""")
display(130,'compact103',r"""\foreach \x in {0,2.35,7.38}{\node[blob] at (\x,0) {};}
\foreach \x in {0,2.35,5.03}{
 \draw[virtual] (\x+.4,0)--node[below=2pt] {$k$} (\x+1.95,0);}
\node at (4.88,0) {$\cdots$};""")
display(134,'series103',r"""\draw[fullphoton] (-4,0)--(-2.65,0);
\node at (-2.16,0) {$=$};
\draw[virtual] (-1.65,0)--(-.34,0);
\node at (.18,0) {$+$};
\draw[virtual] (.75,0)--(1.95,0) (2.75,0)--(3.95,0);
\node[proper] at (2.35,0) {};
\node at (4.47,0) {$+$};
\node at (-2.96,-1.46) {$+$};
\draw[virtual] (-2.4,-1.46)--(-1.2,-1.46) (-.4,-1.46)--(.8,-1.46) (1.6,-1.46)--(2.8,-1.46);
\node[proper] at (-.8,-1.46) {};
\node[proper] at (1.2,-1.46) {};
\node at (3.65,-1.46) {$+\;\cdots$};""")
def scripts():
 for i in pages:
  page(i,lambda t:re.sub(r'(?<![a-zA-Z\\])i(?=\\langle|D_|\\mathscr|e\^)',r'\\ii ',re.sub(r'\\mathcal\{([DPG])\}',r'\\mathscr{\1}',t)))

_save=save
def save():
 scripts()
 _save()

edit(473,('representation. in the interaction representation.','representation.'))
line(173,r'\['+file('selfenergy104',r"""\draw[fullphoton] (-4,0)--node[below=2pt] {$k$} (-2.7,0);
\node at (-2.2,0) {$=$};
\draw[virtual] (-1.7,0)--node[below=2pt] {$k$} (-.4,0);
\node at (.1,0) {$+$};
\draw[virtual] (.6,0)--node[below=2pt] {$k$} (1.9,0) (2.8,0)--node[below=2pt] {$k$} (4.1,0);
\draw[external,fill=FieldTeal!7] (1.9,-.45) rectangle (2.8,.45);""")+r'\]')
line(195,lambda t:t.replace(r'\left\{ \sum',r'\left\{\begin{gathered} \sum').replace(r'\right. \\ &\quad \left.',r'\\').replace(r'\right\}',r'\end{gathered}\right\}'))
edit(480,(r'T A^',r'\mathrm{T} A^'),(r'T j_',r'\mathrm{T} j_'),(' i e^2',r' \ii e^2'))
edit(481,(r'\tau, \xi',r'\tau, \bm{\xi}'),(r'\cdot \xi',r'\cdot \bm{\xi}'),(r'\tau \geq 0',r'\tau \gtrless 0'),(r'e^{\mp i P_n',r'\e^{\mp \ii P_n'),(r'\pi i e',r'\pi \ii e'))

save()
