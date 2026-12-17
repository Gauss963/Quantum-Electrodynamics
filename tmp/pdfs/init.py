from pathlib import Path
import re
src=Path('../Physical-Kinetics')
s=(src/'main.tex').read_text().replace('Lifshitz & Pitaevskii, Course of Theoretical Physics, Vol. 10','Berestetskii, Lifshitz & Pitaevskii, Course of Theoretical Physics, Vol. 4').replace('PHYSICAL KINETICS (First edition)','QUANTUM ELECTRODYNAMICS (Second edition)').replace('PHYSICAL KINETICS','QUANTUM ELECTRODYNAMICS').replace('Physical Kinetics, Volume 10','Quantum Electrodynamics, Volume 4').replace('pdfauthor={E. M.', 'pdfauthor={V. B. Berestetskii, E. M.').replace(r'\author{E.',r'\author{V.\,B.~BERESTETSKII \and E.')
s=s.replace(r'\input{chapter1}',r'''\input{introduction}
\input{chapter1}''').replace(r'\backmatter',r'''\input{chapter13}
\input{chapter14}
\backmatter''').replace('\\tableofcontents\n\\input{preface}', '\\input{preface}\n\\tableofcontents')
s=s.replace(r'\renewcommand{\sectionmark}[1]{\markright{\S\thesection.\enspace #1}}',r'''\newcommand{\shortmark}[1]{\markright{\S\thesection.\enspace #1}}
\renewcommand{\sectionmark}[1]{\shortmark{#1}}
\renewcommand{\chaptermark}[1]{\markboth{\thechapter.\enspace #1}{}}''')
s=s.replace(r'\newcommand{\coll}{\mathit C}',r'''\newcommand{\four}[1]{\left(#1\right)}
\newcommand{\ket}[1]{\lvert #1\rangle}
\newcommand{\bra}[1]{\langle #1\rvert}
\DeclareMathOperator{\Sp}{Sp}
\DeclareMathOperator{\Tr}{Tr}
\DeclareMathOperator{\Res}{Res}''')
Path('main.tex').write_text(s)
Path('tools/chapter.py').write_text((src/'tools/chapter.py').read_text().replace('range(1, 13)','range(1, 15)').replace("before.count(r'\\section{')","1 + before.count(r'\\section{')"))
Path('diagram-styles.tex').write_text((src/'diagram-styles.tex').read_text().split('% Chapter X')[0])
c=Path('cover/Quantum-Electrodynamics.tex').read_text().split(r'\input{cover-layout}')[0]
l=Path('cover/cover-layout.tex').read_text()
s=r'''% Integrated from the two original cover sources in cover/.
\thispagestyle{empty}
\begingroup
'''+c[c.index(r'\def\coColors'):] + r'''\newfontfamily\hbfont{texgyreheros}[Extension=.otf,UprightFont=*-bold]
\newfontfamily\hrfont{texgyreheros}[Extension=.otf,UprightFont=*-regular]
'''+l[l.index('\n'+r'\coColors')+1:l.index(r'\begin{document}')]+r'''\noindent\begin{tikzpicture}[remember picture,overlay]
\begin{scope}[shift={(current page.north west)},x=\pxx,y=-\pxy]
'''+l[l.index('  '+r'\useasboundingbox'):l.index(r'\end{tikzpicture}')]+r'''\end{scope}
\end{tikzpicture}
\endgroup
'''
Path('cover.tex').write_text(s)
