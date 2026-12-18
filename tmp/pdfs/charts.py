from scipy.special import airy,digamma,zeta
from scipy.integrate import quad
from math import *
import numpy as np, cv2
from pathlib import Path
def spec(t,z):
 h=z/3
 d=h+2/3
 if t<=0 or t*h>=d:return 0
 x=(t/(d-t*h))**(2/3)
 if x>18:return 0
 return -t/d**2*(quad(lambda k:airy(k)[0],x,25)[0]+(2/x+t*h*h/d*sqrt(x))*airy(x)[1])
def intensity(z):
 h=z/3
 return -.75*quad(lambda x:(4+5*h*x**1.5+4*h*h*x**3)/(1+h*x**1.5)**4*airy(x)[1]*x,0,30)[0]
for z in [0,.2,1,2,3,10]:
 print(z,max((spec(t,z),t) for t in np.arange(.02,2.77,.02)),[round(spec(t,z),4) for t in [.5,1,2,2.75]],intensity(z))
from scipy.interpolate import PchipInterpolator as pchip
def chart(n,w,h,x,y,xlab,ylab,xt,yt,subtitle,skip=1,extra=False):
 global a,X,Y,N,W,H
 N=n
 W=w;H=h
 X=lambda v:(v-x[0])*w/(x[1]-x[0])
 Y=lambda v:(v-y[0])*h/(y[1]-y[0])
 a=['% '+subtitle,r'\begin{tikzpicture}[mechanics,font=\footnotesize]']
 for i,b in enumerate(xt):
  pos,lab=b if isinstance(b,tuple) else (b,'%g'%b)
  if not extra:a.append(r'\draw[Guide!32,thin] (%.4f,0)--++(0,%.3f);'%(X(pos),h))
  if i%skip==0:a.append(r'\node[below] at (%.4f,0) {$%s$};'%(X(pos),lab))
 for i,b in enumerate(yt):
  pos,lab=b if isinstance(b,tuple) else (b,'%g'%b)
  if not extra:a.append(r'\draw[Guide!32,thin] (0,%.4f)--++(%.3f,0);'%(Y(pos),w))
  if pos!=0 or extra:a.append(r'\node[left] at (0,%.4f) {$%s$};'%(Y(pos),lab))
 a.append(r'\draw[Guide] (0,0) rectangle (%g,%g);'%(w,h))
 a.append(r'\node[below=13pt] at (%g,0) {$%s$};'%(w/2,xlab))
 a.append(r'\node[left=20pt] at (0,%g) {$%s$};'%(h/2,ylab))
def plot(xs,f,col='BodyBlue'):
 pts=[(X(x),Y(f(x))) for x in xs if -.005<Y(f(x))<H+.005]
 pts=cv2.approxPolyDP(np.array(pts,dtype=np.float32),.002,False)[:,0,:]
 a.append(r'\draw[line width=1.05pt,'+col+']\n'+' -- '.join('(%.4f,%.4f)'%tuple(p) for p in pts)+';')
def done():
 a.append(r'\end{tikzpicture}')
 Path('figures/fig%03d.tex'%N).write_text('\n'.join(a)+'\n')
chart(13,11.7,7.7,(-2,2),(0,1),r'\omega/m',r'\dfrac{\sigma}{(8\pi/3)\,r_e^2}',[(log10(t),'%g'%t) for t in [.01,.02,.05,.1,.2,.5,1,2,5,10,20,50,100]],np.arange(6)/5,'Logarithmic abscissa. Interpolated from the printed curve (p. 358).')
plot(np.linspace(-2,2,500),pchip(np.log10([.01,.02,.05,.1,.2,.5,1,2,5,10,20,50,100]),[.979,.962,.923,.88,.805,.679,.57,.435,.282,.171,.097,.027,.014]))
done()
chart(14,9,5.8,(0,1),(0,1),r'\omega_1/m',r'F(\omega_1)',np.arange(11)/10,np.arange(6)/5,'Photon spectrum, section 89.',2)
plot(np.linspace(0,1,501),lambda u: u if u in (0,1) else u*(1-u)/(2-u)**2+(2-u)/u+(2*(1-u)/u**2-2*(1-u)**2/(2-u)**3)*log1p(-u))
done()
chart(15,10,6.5,(0,2.75),(0,.4),r'\omega/\omega_c',r'\dfrac{2}{3 I_{\rm cl}}\,\dfrac{\dd I}{\dd(\omega/\omega_c)}',np.arange(6)/2,np.arange(5)/10,'P. 383. Shape-preserving interpolation of the six curves as drawn.')
for j,(z,col,yy) in enumerate([
 ('0','BodyBlue',[.28,.329,.373,.384,.381,.366,.325,.276,.231,.189,.156,.128,.105,.083,.064]),
 ('0.2','ForceRed',[.238,.304,.349,.359,.353,.328,.274,.219,.171,.137,.103,.079,.055,.033,.014]),
 ('1','FieldTeal',[.122,.148,.177,.195,.202,.207,.187,.143,.101,.065,.032,.012,.003,0,0]),
 ('2','AngleInk',[.078,.092,.116,.132,.141,.146,.132,.096,.053,.019,.002,0,0,0,0]),
 ('3','orange!85!black',[.062,.078,.095,.103,.108,.11,.10,.068,.027,.001,0,0,0,0,0]),
 ('10','cyan!65!black',[.013,.021,.031,.036,.039,.041,.042,.028,0,0,0,0,0,0,0])]):
 f=pchip([0,.04,.08,.16,.28,.375,.5,.75,1,1.25,1.5,1.75,2,2.25,2.5,2.75], [0]+yy)
 if j==5:f=pchip([0,.02,.06,.12,.24,.44,.68,.80,.94,1,1.08,1.13,1.18,1.21],[0,.01,.017,.024,.033,.04,.042,.041,.035,.027,.013,.004,.0007,0])
 end=[2.75,2.75,2.25,1.87,1.52,1.2][j]
 plot(np.linspace(0,end**.5,300)**2,f,col)
 a.append(r'\draw[%s,line width=1.1pt] (10.35,%g)--++(.66,0) node[right,black] {$%s$};'%(col,6.1-.66*j,(r'3\chi=' if j else r'\chi=')+z))
done()
chart(16,8,7.9,(0,1.65),(0,1),r'3\chi',r'\dfrac{I}{I_{\rm cl}}',np.arange(4)/2,np.arange(11)/10,'Radiation intensity (90.25), normalized to the classical limit.')
plot(np.linspace(0,1.65,150),intensity)
done()
chart(18,8.2,6.8,(0,.4),(1.06,1.206),r'\nu',r'\dfrac{f(\nu)}{\nu^2}',np.arange(9)/20,np.arange(53,61)/50,'Coulomb correction from the digamma function, section 95.',2)
plot(np.linspace(0,.4,301),lambda x:(digamma(1+1j*x)-digamma(1)).real/x**2 if x else zeta(3))
done()
chart(24,9.6,5.6,(-1,3),(-6,.8),r'\hbar\omega/mc^2',r'\dfrac{\sigma}{10^{-30}\,\mathrm{cm}^2}',[(t,'10^{%d}'%t) for t in range(-1,4)],[(t,'10^{%d}'%t) for t in [-6,-3,0]],'Log-log interpolation of Fig. 24, preserving the threshold break.',extra=True)
a.append(r'\draw[guide] (2.4,0)--(2.4,5.18);\foreach \x in {4.8,7.2} \draw[Guide] (\x,0)--++(0,.12);\foreach \y in {2.47,4.94} \draw[Guide] (0,\y)--++(.12,0);')
plot(np.linspace(-.87,0,160),pchip([-.87,-.6,-.35,-.18,-.06,0],[-6,-4.4,-2.79,-1.53,-.39,.31]))
plot(np.linspace(0,3,360),pchip([0,.16,.35,.6,1,1.5,2,2.5,3],[.31,.35,.31,.12,-.48,-1.43,-2.42,-3.45,-4.49]))
done()
