from base import *
for i in range(19,31):
 page(i,lambda s:s.replace(r'\Delta \mathbf{A}',r'\nabla^2 \mathbf{A}').replace(r'\hat{e}',r'\hat{c}').replace(r'\hat{P}_{k\alpha} = \hat{Q}',r'\hat{P}_{k\alpha} = \dot{Q}').replace(r'P_{k\alpha} = \hat{Q}',r'P_{k\alpha} = \dot{Q}').replace(r'_{k\alpha',r'_{\mathbf{k}\alpha').replace(r"_{k'\alpha",r"_{\mathbf{k}'\alpha").replace(r"\delta_{kk'}",r"\delta_{\mathbf{k}\mathbf{k}'}").replace(r'_{k,',r'_{\mathbf{k},').replace(r'}_k',r'}_{\mathbf{k}}').replace(r'\sum_k',r'\sum_{\mathbf{k}}').replace(r'N_k',r'N_{\mathbf{k}}'))
edit(21,('values of $k$',r'values of $\mathbf{k}$'),('= -i;',r'= -\ii;'),(r'\pm i P',r'\pm \ii P'))
edit(23,(r'\hat{\mathbf{P}}_{',r'\hat{P}_{'),(r'\[i \partial',r'\[\ii \partial'))
edit(24,(r'\hat{A}',r'\hat{\mathbf A}'),(r'\e^{i(',r'\e^{\ii ('),(r'\{-i(',r'\{-\ii ('))
edit(26,('can not','cannot'),(r'\emph{gauge}'+'\n\n',r'\emph{gauge}'+'\n'))
edit(27,(r'\emph{transformation of the form}',r'\emph{transformation} of the form'),(r'k_\mu x^\nu',r'k_\nu x^\nu'))
edit(28,(r'-i(k_',r'-\ii(k_'))
edit(29,(r'\ll',r'\leq'),(r'\sqrt{(\hbar c)/(c\Delta t)^2}',r'\frac{\sqrt{\hbar c}}{(c\Delta t)^2}'))
edit(30,(r'\hat{E}',r'\hat{\mathbf E}'),(r'\hat{H}',r'\hat{\mathbf H}'))
edit(30,('its orbital angular momentum $l$ and its intrinsic angular momentum or spin $s$',r'its orbital angular momentum $\mathbf{l}$ and its intrinsic angular momentum or spin $\mathbf{s}$'))
page(31,lambda t: re.sub(r'\\hat\{([sl])\}(?!_)',r'\\hat{\\mathbf{\1}}',t))
edit(32,('1, 2, 3, ....',r'$1,2,3,\ldots$.'),(r'2\textsuperscript{j}','$2^j$'))
edit(33,(r'\mathbf{I}',r'\mathbf{l}'),(r'\hat{\mathbf{j}}_z',r'\hat{j}_z'),(r'\mathbf{a} \mathbf{Y}_{jm}',r'\mathbf{a} Y_{jm}'),(r'$\mathbf{Y}_{jm}$ are the ordinary',r'$Y_{jm}$ are the ordinary'),(r'\mathbf{Y}_{lm}',r'Y_{lm}'),('ie_{ikl}',r'\ii e_{ikl}'),('Berestetskiï',r'Berestetski\u{\i}'),(r'\hat{s}$',r'\hat{\mathbf{s}}$'))
edit(34,(r'\hat{j}^2',r'\hat{\mathbf{j}}^2'),(r'\hat{l}^2',r'\hat{\mathbf{l}}^2'),(r'\Delta_{\mathbf{n}}',r'\nabla^2_{\mathbf{n}}'))
edit(35,(r'\nabla_n',r'\nabla_{\mathbf n}'),(r'\Delta_n',r'\nabla^2_{\mathbf n}'),('Y_{jm}^{(',r'\mathbf{Y}_{jm}^{('))
edit(36,(r'\omega^3/2',r'\omega^{3/2}'),(r'\mathbf{C}','C'),(r'\mathbf{n}\mathbf{Y}_{jm}',r'\mathbf{n}Y_{jm}'),(r'C\mathbf{Y}_{jm}','C Y_{jm}'))
line(338,r'''\[\begin{aligned}
w(\theta)&=(-1)^{m+1}\frac{(2j+1)^2}{4\pi}\sum_{n=0}^\infty(4n+1)\\
&\quad{}\times\threej{j}{j}{2n}{0}{0}{0}\threej{j}{j}{2n}{m}{-m}{0}\sixj{j}{j}{2n}{j}{j}{1}P_{2n}(\cos\theta).
\end{aligned}\tag{7.12}\]''')
line(346,r'''\[\left.\begin{aligned}
(-1)^{j+m+\lambda+1}(\mathbf Y_{jm}^{(e)})_\lambda &=-\sqrt j \threej{j+1}{1}{j}{m+\lambda}{-\lambda}{-m}Y_{j+1,m+\lambda}\\
&\quad +\sqrt{j+1}\threej{j-1}{1}{j}{m+\lambda}{-\lambda}{-m}Y_{j-1,m+\lambda},\\[4pt]
(-1)^{j+m+\lambda+1}(\mathbf Y_{jm}^{(m)})_\lambda &=-\sqrt{2j+1}\threej{j}{1}{j}{m+\lambda}{-\lambda}{-m}Y_{j,m+\lambda},\\[4pt]
(-1)^{j+m+\lambda+1}(\mathbf Y_{jm}^{(l)})_\lambda &=\sqrt{j+1}\threej{j+1}{1}{j}{m+\lambda}{-\lambda}{-m}Y_{j+1,m+\lambda}\\
&\quad+\sqrt j\threej{j-1}{1}{j}{m+\lambda}{-\lambda}{-m}Y_{j-1,m+\lambda}.
\end{aligned}\right\}\tag{7.16}\]''')
edit(38,('||a||',r'\Vert\mathbf a\Vert '),('||n||',r'\Vert\mathbf n\Vert '),(r'\nabla_n',r'\nabla_{\mathbf n}'),('||',r'\Vert '))
edit(40,(r'\xi_3, \dagger$',r'\xi_3$,')) 
page(40,lambda t:movenote(t,r'\xi_3$,','These are not').rstrip()+'\n')
edit(41,(r'4-vector $\mathbf{e}$','4-vector $e$'),(r'(e^*, -\mathbf',r'(e_0^*, -\mathbf'))
edit(43,(r'\xi \cdot \sigma',r'\bm{\xi} \cdot \bm{\sigma}'),(r'\xi = (',r'\bm{\xi} = ('),(r'$\xi$ is',r'$\bm{\xi}$ is'))
edit(46,(r'\mathbf{e}_i^*',r'e_{1i}^*'),(r'\mathbf{e}_k^*',r'e_{2k}^*'))
save()
edit(29,(r'\leq 1',r'\lesssim 1'),(r'\bar{\mathbf{E}}^2',r'\overline{\mathbf{E}^2}'))
save()
