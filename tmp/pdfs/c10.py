from base import *
for b in [958,964]:
 a,d,f=raw.splitlines()[b-1:b+2]
 edit(416,('\n'.join([a,d,f]),r'\[\begin{gathered}'+a[2:-8].replace(r'd_{\mathbf{k}}',r'\dd o_{\mathbf{k}}')+r' \\ '+d[2:-3].replace(r'\left\{',r'\Bigg\{')+r' \\ {}'+f[2:].replace(r'\right\}',r'\Bigg\}').replace(r'\tag',r'\end{gathered}\tag')) )
a,d=raw.splitlines()[973:975]
edit(417 if a in pages[417] else 416,(a+'\n'+d,r'\[\begin{gathered}'+a[2:-3].replace(r'\left\{',r'\Bigg\{',1)+r' \\ {}'+d[2:].replace(r'\left[',r'\Bigg[').replace(r'\right]',r'\Bigg]').replace(r'\right\}',r'\Bigg\}').replace(r'+ \frac{m^2 \omega}',r'\\ {}+ \frac{m^2 \omega}').replace(r'\tag',r'\end{gathered}\tag')))
line(1421,lambda t:t.replace(r'\left\{ &',r'\Bigg\{ &').replace(r' - \right.',r'').replace(r' - \\ & \left.',r' \\ &').replace(r'\right\}',r'\Bigg\}'))
edit(468,(r' - \right. \\',r' \right. \\'),(r'\tag{101.18}'+'\n'+r' \end{aligned}',r'\end{aligned}\tag{101.18}'))
save()
