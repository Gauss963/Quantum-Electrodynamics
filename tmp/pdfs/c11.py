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
  page(i,lambda t:re.sub(r'(?<![a-zA-Z\\])i(?=\\langle|D_|\\mathscr|e\^)',r'\\ii ',re.sub(r'\\mathcal\{([DPGM])\}',r'\\mathscr{\1}',t)))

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


for i,x in ((478,'0'),(484,'1'),(485,'i')):
 edit(i,('^{('+x+')}','^{(l)}'))
tad=file('tadpole105',r"""\draw[fermion] (1,0)--(0,0);
\draw[fermion] (0,0)--(-1,0);
\draw[virtual] (0,0)--(0,.65);
\draw[electron,flow=.88] (0,.65)..controls (-1,1.95) and (1,1.95)..(0,.65);""",'scale=.83')
line(244,lambda t:t[:-1]+r'\['+tad+r'\]}'+'\n'+graph('105.4',r"""\draw[fermion,line width=1.75pt] (-3.7,1.73)--(-5.04,1.73);
\node at (-3.16,1.73) {$\approx$};
\draw[fermion] (-1.22,1.73)--(-2.6,1.73);
\node at (-.72,1.73) {$+$};
\begin{scope}[shift={(1.12,1.73)}]\mixedloop\end{scope}
\node at (2.97,1.73) {$+$};
\begin{scope}[shift={(-3.7,0)}]
 \selfline
 \draw[virtual] (-.915,0) to[bend left=74] (-.305,0) (.305,0) to[bend left=74] (.915,0);
\end{scope}
\node at (-1.85,0) {$+$};
""" + r'\begin{scope}[xshift=3.7cm]\selfterms{-1}\end{scope}','scale=.87'))
after(248,graph('105.5',r"""\draw[electron] (-5,1.8)--(-2.2,1.8);
\node[blob,minimum size=10mm] at (-3.6,1.8) {$-\ii\mathscr{M}$};
\node at (-1.64,1.8) {$\approx$};
\begin{scope}[shift={(.26,1.8)},yscale=-1]\mixedloop\end{scope}
\node at (2.1,1.8) {$+$};
\selfterms1"""))
edit(483,(r'^{int}',r'^{\mathrm{int}}'),(r'iG$',r'\ii G$'))
a=pages[485].index(' If the function')
b=pages[485][a:].strip().replace(r'\iint \int \frac',r'\iint \frac').replace(r'\iint \int',r'\iiint')
pages[485]=pages[485][:a].rstrip().replace('representation, we have','representation,'+r'\fn{'+b+'} we have')+'\n\n'
for i in range(482,486):
 page(i,lambda t:re.sub(r'(?<![a-zA-Z\\])T(?=[\[\$\\ ]|e\^)',r'\\mathrm{T}',t).replace(r'-i \langle',r'-\ii \langle'))


edit(486,(r'{int}',r'{\mathrm{int}}'),(r'\iint K',r'\iiint K'),(' + ip_2',r' + \ii p_2'),(' - ip_1',r' - \ii p_1'))
def threelegs(rad):
 return r"""\draw[photon] (0,1.58) -- node[right=2pt] {$k$} (0,0);
\draw[fermion] (1.25,-1.13) node[right] {$p_1$} -- (0,0);
\draw[fermion] (0,0) -- (-1.25,-1.13) node[left] {$p_2$};
"""+(r'\node[blob,minimum size=9mm] at (0,0) {};' if rad else '')
after(302,graph('106.4',threelegs(True)))
after(311,graph('106.7',threelegs(False),'scale=.81'))
after(313,graph('106.8',r"""\draw[electron] (-.54,-.81)--(0,-.27)--(.54,-.81);
\draw[virtual] (0,-.27)--(0,.35) (0,1.12)--(0,1.62);
\draw[electron] (0,.35) to[bend left=62] (0,1.12) to[bend left=62] (0,.35);
\foreach \x in {3,6,9}{
 \draw[electron] (\x-.95,-.81)--(\x,.14)--(\x+.95,-.81);
 \draw[virtual] (\x,.14)--(\x,1.62);}
\draw[virtual] (2.2,-.66) to[bend left=76] (2.77,-.09);
\draw[virtual] (6.23,-.09) to[bend left=76] (6.8,-.66);
\draw[virtual] (8.35,-.51)--(9.65,-.51);"""))
after(321,graph('106.10',r"""\draw[fermion] (.67,-1)--(0,0);
\draw[fermion] (0,0)--(-.67,-1);
\draw[photon] (0,1.03)--(0,0);
\node[vertex,inner sep=2pt,label=left:{$-\ii e\Gamma$}] at (0,0) {};
\node at (1.22,0) {$\approx$};
\foreach \x/\y/\l in {2.44/0/a,4.88/0/b,7.32/0/c,9.76/0/d,0/-2.94/e,2.44/-2.94/f,4.88/-2.94/g,7.32/-2.94/h,9.76/-2.94/i}{
 \begin{scope}[shift={(\x,\y)}]
 \draw[electron] (-.75,-1)--(0,0)--(.75,-1);
 \draw[virtual] (0,1.03)--(0,0);
 \node at (0,-1.3) {(\l)};
 \end{scope}}
\foreach \x in {3.66,6.1,8.54,10.98}\node at (\x,0) {$+$};
\foreach \x in {1.22,3.66,6.1,8.54}\node at (\x,-2.94) {$+$};
\draw[virtual] (4.43,-.6)--(5.33,-.6);
\draw[virtual] (7.02,-.4)--(7.62,-.4) (6.78,-.72)--(7.86,-.72);
\draw[virtual] (9.46,-.4)--(10.3,-.72) (9.22,-.72)--(10.06,-.4);
\foreach \x in {0,2.44,4.88,7.32}\draw[virtual] (\x-.48,-3.58)--(\x+.48,-3.58);
\foreach \x/\s/\y in {0/1/-2.94,2.44/-1/-2.94,4.88/1/-2.66,7.32/-1/-2.66}{
 \begin{scope}[shift={(\x,\y)},xscale=\s]
 \ifdim\y pt<-2.8pt
 \draw[virtual] (-.675,-.9) to[bend left=81] (-.285,-.38);
 \else
 \draw[virtual] (-.63,-1.12) to[bend left=81] (-.1275,-.45);
 \fi
 \end{scope}}
\draw[virtual] (9.28,-3.58)--(9.49,-3.58) (10.03,-3.58)--(10.24,-3.58);
\draw[electron] (9.49,-3.58) to[bend left=58] (10.03,-3.58) to[bend left=58] (9.49,-3.58);""",'scale=.92'))
edit(488,(r'$\Gamma, \dagger$',r'$\Gamma$,'))
page(488,lambda t:movenote(t,r'ones $\Gamma$,','The resulting diagrams'))
edit(489,(r'one operator $\hat{\psi}',r'one operator $\hat{\bar{\psi}}'),('nr,sl','nr,st'),('_{lm}(p_2)','_{tm}(p_2)'))


edit(488,(r'written'+'\n\nThis equation',r'written'+'\n'+graph('106.11',r"""\draw[photon] (0,.97)--(0,0);
\draw[fermion] (.76,-.96)--(0,0);
\draw[fermion] (0,0)--(-.76,-.96);
\node[vertex,inner sep=2pt] at (0,0) {};
\node at (1.16,0) {$=$};
\draw[virtual] (2.3,.97)--(2.3,0);
\draw[electron] (1.54,-.96)--(2.3,0)--(3.06,-.96);
\foreach \x in {3.45,5.75,8.05}\node at (\x,0) {$+$};
\foreach \x in {4.6,6.9}{
 \begin{scope}[xshift=\x cm]
 \draw[virtual] (0,.97)--(0,.53);
 \draw[electron] (-.81,-.96)--(0,.53)--(.81,-.96);
 \draw[electron,line width=1.85pt] (-.54,-.463)--(0,.53)--(.54,-.463);
 \foreach \y in {-.54,.54}\node[vertex,inner sep=2pt] at (\y,-.463) {};
 \node[vertex,inner sep=2pt] at (0,.53) {};
 \end{scope}}
\draw[fullphoton] (4.06,-.463)--(5.14,-.463);
\draw[fullphoton] (6.63,.033)--(7.44,-.463) (7.17,.033)--(6.36,-.463);
\foreach \x in {6.63,7.17}\node[vertex,inner sep=2pt] at (\x,.033) {};
\node at (8.94,-.17) {$\cdots$};""")+'\n\nThis equation'))
after(339,graph('106.12',r"""\foreach \y/\a/\b in {1/1/3,-1/2/4}{
 \draw[fermion] (1.1,\y) node[right] {$p_\a$} --(0,0);
 \draw[fermion] (0,0)--(-1.1,\y) node[left] {$p_\b$};}
\node[blob,minimum size=10mm] at (0,0) {};"""))
display(347,'disconnected106',r"""\foreach \x/\y/\a/\b in {0/.58/1/3,0/-.58/2/4,5/.58/1/4,5/-.58/2/3}{
 \draw[fermion] (\x+1.37,\y) node[right] {$p_\a$}--(\x+.38,\y);
 \draw[fermion] (\x-.38,\y)--(\x-1.37,\y) node[left] {$p_\b$};
 \node[blob] at (\x,\y) {};}
\node at (2.5,0) {or};""")


edit(490,(r'\Psi',r'\mathcal{G}'),(']u_i',']u_l'))
display(367,'irreducible107',r"""\mixedloop
\foreach \x in {-.98,.98} \node[below] at (\x,0) {$p$};""")
display(369,'assignment107',r"""\foreach \d in {0,4.6}{
 \begin{scope}[shift={(\d,0)}]
 \draw[electron] (-1.56,0)--(-.61,0) to[bend left=55] (.61,0)--(1.56,0);
 \draw[virtual] (-.61,0) to[bend right=55] (.61,0)
 (.426,.195) to[bend left=49] (1.07,0);
 \end{scope}}
\draw[FieldTeal,thick] (0,-.64) rectangle (1.28,.64)
 (3.77,-.83) rectangle (5.43,.83);""")
mass=r"""\draw[fermion] (1.52,0)--(.62,0) (-.62,0)--(-1.52,0);
\foreach \x in {-1.35,1.35} \node[below] at (\x,0) {$p$};"""
after(372,graph('107.1',mass+r"""
\draw[FieldTeal,thick] (0,0) ellipse (.62 and .43);
\node at (0,0) {$-\ii\mathscr M$};
\node at (2.05,0) {$=$};
\begin{scope}[shift={(4.16,0)}]
"""+mass+r"""
\draw[fermion,line width=1.6pt] (.62,0) to[bend right=57] node[above] {$p+k$} (-.62,0);
\draw[fullphoton] (.62,0) to[bend left=57] node[below] {$k$} (-.62,0);
\node[vertex,inner sep=2.3pt] at (.62,0) {};
\end{scope}"""))
after(377,graph('107.3',r"""\draw[photon] (1.53,0)--(.52,0) (-.52,0)--(-1.53,0);
\node[blob,minimum size=10.4mm] at (0,0) {$\frac{\ii\mathscr P}{4\pi}$};
\node at (2.06,0) {$=$};
\begin{scope}[shift={(4.22,0)}]
\draw[photon] (1.55,0)--node[below] {$k$} (.66,0);
\draw[photon] (-1.55,0)--node[below] {$k$} (-.66,0);
\draw[fermion,line width=1.6pt] (.66,0) to[bend right=57] node[above] {$p+k$} (-.66,0);
\draw[fermion,line width=1.6pt] (-.66,0) to[bend right=57] node[below] {$p$} (.66,0);
\node[vertex,inner sep=2.3pt] at (.66,0) {};
\end{scope}"""))
edit(491,('_{ii}','_{il}'),(r'\mathcal{G}_{ik}',r'\mathcal{G}_{lk}'),(r"\gamma_{il}''",r'\gamma^\nu_{il}'),("K_{ik}''",r'K_{lk}^\nu'))
edit(492,(' e^{-ip',r' \e^{-ip'))
ward=r"""\draw[fermion,line width=1.6pt] (1,0)--node[below] {$p$} (0,0);
\draw[fermion,line width=1.6pt] (0,0)--node[below] {$p+q$} (-1,0);
\draw[photon] (0,1.22)--node[right=2pt] {$q$} (0,0);
\node[vertex,inner sep=2pt] at (0,0) {};"""
pref=r'\ii\delta\mathscr{G}(p+q,p)='
after(413,r'\['+pref+file('external108',ward.replace('[photon]','[fullphoton,flow]'))+r'\]')
after(417,graph('108.5',ward,prefix=pref))


after(436,graph('108.10',r"""\draw[photon] (1.56,0)--(.55,0);
\draw[photon] (-.55,0)--(-1.56,0);
\draw[FieldTeal,thick] (-.55,-.5) rectangle (.55,.5);
\node at (0,0) {$\frac{\ii\mathscr P}{4\pi}$};
\node at (2,0) {$\approx$};
\begin{scope}[shift={(4.05,0)}]
\qedloop00
\node[above] at (0,.33) {$p+k$};
\node[below] at (0,-.33) {$p$};
\draw[photon] (1.63,0)--(.66,0);
\draw[photon] (-.66,0)--(-1.63,0);
\end{scope}"""))
after(438,graph('108.11',r"""\draw[virtual] (2,0)--(.96,0) (-.96,0)--(-2,0);
\draw[FieldTeal,thick] (-.96,-.58) rectangle (.96,.58);
\node at (0,0) {$-\frac{\ii e}{4\pi}\,\frac{\partial\mathscr P}{\partial k}$};
\node at (2.42,0) {$\approx$};
\begin{scope}[shift={(4.55,0)}]
\draw[photon] (1.65,0)--node[below=1pt] {$k$} (.61,0);
\draw[photon] (-.61,0)--node[below=1pt] {$k$} (-1.65,0);
\draw[fermion] (.61,0)--node[right=4pt] {$p+k$} (0,.79);
\draw[fermion] (0,.79)--node[left=4pt] {$p+k$} (-.61,0);
\draw[fermion] (-.61,0) to[bend right=48] node[below] {$p$} (.61,0);
\draw[virtual] (0,.79)--node[right] {$k'=0$} (0,1.54);
\end{scope}"""))
display(442,'derivative108',r"""\node at (-5.13,2.5) {$\dfrac{\partial}{\partial k^\mu}\Bigg\{$};
\begin{scope}[shift={(-2.33,2.5)}]
\draw[photon] (-1.31,0)--node[above] {$k$} (-2.12,0);
\draw[photon] (2.12,0)--node[above] {$k$} (1.31,0);
\foreach \x in {-.89,.89}{
 \begin{scope}[shift={(\x,0)}]
 \draw[fermion] (.42,0)--(0,.68);
 \draw[fermion] (0,.68)--(-.42,0);
 \draw[fermion] (-.42,0)--(0,-.68);
 \draw[fermion] (0,-.68)--(.42,0);
 \end{scope}}
\draw[virtual] (-.89,.68)--node[above] {$k-q_1-q_2$} (.89,.68)
 (-.47,0)--node[above] {$q_2$} (.47,0)
 (-.89,-.68)--node[above] {$q_1$} (.89,-.68);
\node at (2.48,0) {$\Bigg\}$};
\end{scope}
\foreach \x/\op in {-4.05/=,0/+,4.05/+}{
 \begin{scope}[shift={(\x,0)}]
 \node at (-2,0) {$\op$};
 \draw[virtual] (-1.77,0)--(-1.16,0) (-.43,0)--(.43,0) (1.16,0)--(1.77,0) (-.79,-.59)--(.79,-.59);
 \draw[electron] (-1.16,0)--(-.79,-.59)--(-.43,0) (.43,0)--(.79,-.59)--(1.16,0);
 \end{scope}}
\begin{scope}[shift={(-4.05,0)}]
\draw[electron] (-1.16,0)--(-.79,.59)--(-.43,0) (.43,0)--(.79,.59)--(1.16,0);
\draw[virtual] (-.79,.59)--(0,1.03)--(.79,.59) (0,1.03)--node[right] {$k'=0$} (0,1.53);
\end{scope}
\foreach \x/\s in {0/1,4.05/-1}{
 \begin{scope}[shift={(\x,0)},xscale=\s]
 \draw[electron] (-1.16,0)--(-.95,.59)--(-.62,.59)--(-.43,0) (.43,0)--(.79,.59)--(1.16,0);
 \draw[virtual] (-.62,.59)--(.79,.59) (-.95,.59)--node[right] {$k'=0$} (-.95,1.14);
 \end{scope}}""",r'font=\footnotesize')
after(453,graph('108.15',r"""\draw[FieldTeal,thick] (-.66,-.44) rectangle (.66,.44);
\node at (0,0) {$\ii e^2\mathscr S$};
\draw[virtual] (-.66,.44) node[below left] {$\rho$} -- (-1.37,1.18) node[left] {$0$}
 (.66,.44) node[below right] {$\sigma$} -- (1.37,1.18) node[right] {$0$};
\draw[photon] (-.66,-.44) node[below right] {$\mu$} -- (-1.37,-1.18) node[left] {$k$};
\draw[photon] (1.37,-1.18) node[right] {$k$} -- (.66,-.44) node[below left] {$\nu$};"""))
line(468,lambda t:t.replace(r'\\ '+h,r'\\ '+hb))
line(492,graph('109.8',r"""\draw[fermion] (1,0) node[above] {$\mathbf p_1$} -- node[above] {$\varepsilon$} (-1,0) node[above] {$\mathbf p_2$};""",prefix=r'\ii G^{(e)}(\epsilon,\mathbf p_2,\mathbf p_1)=',suffix='.'))
g109=file('eq109-9',r"""\draw[fermion] (3.05,0) node[below] {$\mathbf p_1$} -- node[below] {$\varepsilon$} (1.17,0) node[below right] {$\mathbf p'$} node[above right] {$\mathbf p'-\mathbf k$};
\draw[fermion] (-1.17,0) node[below left] {$\mathbf p''$} -- node[below] {$\varepsilon$} (-3.05,0) node[below] {$\mathbf p_2$};
\draw[fermion] (1.17,0) to[bend right=60] node[above] {$\varepsilon-\omega$} (-1.17,0);
\node at (-.37,0) {$\mathbf p''-\mathbf k$};
\draw[virtual] (-1.17,0) to[bend right=60] node[below] {$\omega,\mathbf k$} (1.17,0);""")
after(493,r'\[\begin{gathered}'+g109+r"""\\
\begin{aligned}
 &=e^2\iiint G^{(e)}(\epsilon,\mathbf p_2,\mathbf p'')\gamma^\mu G^{(e)}(\epsilon-\omega,\mathbf p''-\mathbf k,\mathbf p'-\mathbf k)\\
 &\quad{}\times\gamma^\nu G^{(e)}(\epsilon,\mathbf p',\mathbf p_1)D_{\mu\nu}(\omega,\mathbf k)
 \frac{\dd^4 k}{(2\pi)^4}\frac{\dd^3p'}{(2\pi)^3}\frac{\dd^3p''}{(2\pi)^3}.
\end{aligned}\end{gathered}\tag{109.9}\]""")

edit(495,(r'\mathcal{S}',r'\mathscr{S}'),(r'\mathcal{V}',r'\mathscr{V}'))

after(498,graph('109.10',r"""\draw[fermion] (1.76,0) node[below] {$\mathbf p_1$} -- node[below] {$\varepsilon$} (0,0) node[below right] {$\mathbf p'$};
\draw[fermion] (0,0) node[below left] {$\mathbf p''$} -- node[below] {$\varepsilon$} (-1.76,0) node[below] {$\mathbf p_2$};
\draw[virtual] (0,0)--node[right=4pt] {$0,\mathbf k=\mathbf p''-\mathbf p'$} (0,1.46)
 node[below left] {$\mathbf p$} node[below right] {$\mathbf p+\mathbf k$};
\draw[electron,flow=.91] (0,1.46) .. controls (-.88,2.25) and (-.48,2.86) .. (0,2.86) node[above] {$\omega$}
 .. controls (.48,2.86) and (.88,2.25) .. (0,1.46);"""))
after(506,graph('109.13',r"""\node[draw=FieldTeal,thick,minimum width=36mm,minimum height=10mm] at (0,0) {$-\ii\mathscr M(\varepsilon,\mathbf p_2,\mathbf p_1)$};
\draw[fermion] (3.45,0) node[below] {$\varepsilon$}--(1.8,0) node[below right] {$\mathbf p_1$};
\draw[fermion] (-1.8,0) node[below left] {$\mathbf p_2$}--(-3.45,0) node[below] {$\varepsilon$};"""))
for n in (503,504):line(n,lambda t:t.replace(h,hb,1))
edit(500,('and $'+h+'$ decreases','and $'+hb+'$ decreases'))
for i in (499,500,501):
 edit(i,(r'\gamma \cdot',r'\bm{\gamma} \cdot'))


left110=r"""\foreach \x/\y in {-2.63/.82,-2.93/0,-2.63/-.82}
 \draw[electron,flow=.7] (-1.6,0)--(\x,\y);
\node[blob] at (-1.6,0) {};"""
right110=r"""\foreach \x/\y in {2.63/.82,2.93/0,2.63/-.82}
 \draw[electron,flow=.43] (\x,\y)--(1.6,0);
\node[blob] at (1.6,0) {};
\draw[decorate,decoration={brace,amplitude=4pt}] (3.09,.91)--node[right=4pt] {$P_i$} (3.09,-.91);"""
brace110=r"""\draw[decorate,decoration={brace,amplitude=4pt}] (-3.09,-.91)--node[left=4pt] {$P_f$} (-3.09,.91);"""
after(558,graph('110.1',r"""\draw[fullphoton] (-1.6,0)--node[below=2pt] {$k=P$} (1.6,0);
"""+left110+'\n'+right110.replace('P_i','P')))
after(566,graph('110.4',r"""\foreach \s/\a/\b in {1/a/c,-1/b/d}{
 \draw[fermion] (.8,\s*1.5) node[right] {(\a)} -- (0,\s*.7);
 \draw[fermion] (0,\s*.7) -- (-.8,\s*1.5) node[left] {(\b)};}
\draw[fullphoton] (0,.7)--node[right=2pt] {$\mathbf k$} (0,-.7);"""))
after(590,graph('110.8',r"""\draw[electron,line width=1.65pt] (-1.6,0)--node[below=2pt] {$p=P_i=P_f$} (1.6,0);
"""+left110+'\n'+right110+'\n'+brace110))
display(613,'amplitude110',r"""\draw[fermion,line width=1.65pt] (.2,0) node[right] {$p$}--(-1.6,0);
"""+left110+'\n'+brace110)
after(630,graph('110.16',r"""\draw[fullphoton,flow] (0,1.27)--node[right=2pt] {$k$} (0,0);
\draw[fermion,line width=1.65pt] (1.18,-.84) node[right] {$p_1$} -- (0,0);
\draw[fermion,line width=1.65pt] (0,0)--(-1.18,-.84) node[left] {$p_2$};
\node[vertex,inner sep=2pt] at (0,0) {};"""))
edit(503,('e^2/k^2$. Since',r'e^2/\mathbf k^2$. Since'),('omega^2 - k^2',r'omega^2 - \mathbf k^2'))
edit(506,(r'\mathbf{M}','M'))
for i in (504,505,506,507):
 page(i,lambda t:t.replace(r'\mathcal{U}',r'\mathscr{U}'))
page(507,lambda t:movenote(t,'by $t$,','Not to be confused'))
edit(508,(r'\int_c',r'\int_C'),(r'; re $\Pi$',r'; $\operatorname{re}\Pi$'))
after(677,graph('111.7',r"""\draw[Guide] (-2.02,0)--(0,0);
\draw[ForceRed,very thick] (0,0)--(2.15,0);
\draw[contour,flow] (.06,.29)--(1.4717,.29);
\draw[contour,looparrow] (1.4717,.29) arc (11.15:348.85:1.5);
\draw[contour,flow] (1.4717,-.29)--(.06,-.29);
\draw[contour] (.06,-.29) arc (-90:-270:.29);
\node[above left] at (-1.25,.83) {$C$};
\node[plane] at (1.65,1.39) {$t'$};"""))


after(731,graph('112.2',r"""\begin{scope}[shift={(-4.03,0)},scale=.86]
\node at (-2.16,0) {(a)};
\photonbubble00
\node at (0,-.78) {$r=2$};
\end{scope}
\begin{scope}[shift={(.34,0)}]
\node at (-1.74,0) {(b)};
\draw[fermion] (1.36,0)--(.59,0);
\draw[fermion] (.59,0) to[bend left=54] (-.59,0);
\draw[virtual] (.59,0) to[bend right=54] (-.59,0);
\draw[fermion] (-.59,0)--(-1.36,0);
\node at (0,-.68) {$r=1$};
\end{scope}
\begin{scope}[shift={(4.24,-.28)}]
\node at (-1.13,.22) {(c)};
\draw[fermion] (.52,-.35)--(0,.56);
\draw[fermion] (0,.56)--(-.52,-.35);
\draw[fermion] (-.52,-.35)--(.52,-.35);
\draw[virtual] (-1.04,-.67)--(-.52,-.35) (1.04,-.67)--(.52,-.35) (0,.56)--(0,1.18);
\node at (0,-.89) {$r=1$};
\end{scope}
\begin{scope}[shift={(-3.65,-2.87)}]
\node at (-2.2,.87) {(d)};
\draw[photon] (0,1.92)--node[right] {$k$} (0,1.04);
\draw[fermion] (1.26,-1.06) node[right] {$p_1$}--(.63,-.01);
\draw[fermion] (.63,-.01)--node[right=3pt] {$p_1-f$} (0,1.04);
\draw[fermion] (0,1.04)--node[left=3pt] {$p_2-f$} (-.63,-.01);
\draw[fermion] (-.63,-.01)--(-1.26,-1.06) node[left] {$p_2$};
\draw[photon] (.63,-.01)--node[below=2pt] {$f$} (-.63,-.01);
\node at (0,-1.11) {$r=0$};
\end{scope}
\begin{scope}[shift={(2.21,-2.52)}]
\node at (-1.66,0) {(e)};
\draw[fermion] (.6,.46)--(-.6,.46);
\draw[fermion] (-.6,.46)--(-.6,-.46);
\draw[fermion] (-.6,-.46)--(.6,-.46);
\draw[fermion] (.6,-.46)--(.6,.46);
\foreach \x in {1,-1}\foreach \y in {1,-1}
 \draw[virtual] (.6*\x,.46*\y)--(1.4*\x,1.26*\y);
\node at (0,-1.45) {$r=0$};
\end{scope}"""))
edit(511,('N_y',r'N_\gamma'))
edit(513,(r'\mathcal{I}',r'\mathscr{S}'),(r'\frac{3}{4\pi} - \frac',r'\frac{3}{4\pi}\,\frac'))

save()
