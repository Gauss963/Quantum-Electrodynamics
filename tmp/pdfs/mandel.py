from math import sqrt
from pathlib import Path
def start(n,scale=1):
 global s,number
 number=n
 s=[r'\begin{tikzpicture}[mechanics,scale='+str(scale)+']']
def add(t):s.append(t)
def finish():
 add(r'\end{tikzpicture}')
 Path(f'figures/fig{number:03}.tex').write_text('\n'.join(s)+'\n')
def path(pts):return ' -- '.join('(%0.4f,%0.4f)'%p for p in pts)
def branch(pts,more,color='BodyBlue'):
 add(r'\fill['+color+'!16] '+path(pts+more)+' --cycle;')
 add(r'\draw[boundary,'+color+'] '+path(pts)+';')
def lin(a,b,n=45):return [a+(b-a)*i/n for i in range(n+1)]
for f,D in [(6,1.8),(7,3),(11,1.8)]:
 start(f,.92)
 # y = h ± sqrt(3 x^2 + 4K), K is the product of the other two coordinates.
 add('% Hyperbolae with foci set by the mass ratio. The altitude is normalized to 3.')
 a=sqrt((9-D*D)/3);b=sqrt(((3+1.85)**2-D*D)/3)
 def low(x):return 3-sqrt(3*x*x+D*D)
 top=3+D+.93;l=sqrt(((top-3)**2-D*D)/3)
 branch([(x,6-low(x)) for x in lin(-l,l,66)],[],'FieldTeal')
 if f==11:branch([(x,low(x)) for x in lin(-a,a,52)],[],'AngleInk')
 elif f==6:add(r'\draw[boundary] '+path([(x,low(x)) for x in lin(-a,a,52)])+';')
 for sign in (-1,1):
  branch([(x*sign,low(x)) for x in lin(a,b)],[(sign*3.85,-.55),(sign*3.85,0)])
 if f==11:add(r'\mandelaxes{u}{t}{s}{'+str(top)+'}')
 else:add(r'\mandelaxes{u}{s}{t}{'+str(top)+'}')
 add(r'\node[channel] at (0,%.3f) {%s};'%(top-.28,'I' if f==11 else 'II'))
 add(r'\node[channel] at (-3.22,-.48) {III};\node[channel] at (3.22,-.48) {%s};'%('II' if f==11 else 'I'))
 add(r'\draw[guide] (-1.65,%.3f)--(1.65,%.3f) node[right] {$%s$};'%(3+D,3+D,r's=(m+\mu)^2' if f==11 else r't=4m^2'))
 if f==7:
  add(r'''\node[above=2pt] at (0,0) {$u=s=m^2$};
\fill[FieldTeal] (0,0) circle(1.6pt);
\node at (0,-1.2) {$su=m^4$};''')
 else:
  if f==11:add(r'\node[channel] at (0,.49) {IV};')
  add(r'\draw[guide] (-3.93,1.2)--(3.93,1.2) node[right] {$%s$};'%(r's=(m-\mu)^2' if f==11 else r't=4\mu^2'))
  for sign,label in zip([-1,1],([r'u=m^2\\t=\mu^2',r't=m^2\\u=\mu^2'] if f==11 else [r'u=(m+\mu)^2\\s=(m-\mu)^2',r's=(m+\mu)^2\\u=(m-\mu)^2'])):
   add(r'\draw[Guide,thin,->] (%.3f,-1.83)--(%.3f,-.04);'%(sign*1.25,sign*a))
   add(r'\node[align=center,below] at (%.3f,-1.85) {$%s$};'%(sign*1.32,label.replace('\\\\',r'$\\$')))
 finish()
start(8)
add(r'''\fill[FieldTeal!18] (0,3)--(-1.1547,5)--(1.1547,5)--cycle;
\fill[BodyBlue!16] (1.73205,0)--(3.95,0)--(2.858,-1.95)--cycle;
\fill[BodyBlue!16] (-1.73205,0)--(-3.95,0)--(-2.858,-1.95)--cycle;
\mandelaxes{u}{s}{t}{5}
\node[channel] at (0,4.45) {II};
\node[channel] at (2.81,-.68) {I};
\node[channel] at (-2.81,-.68) {III};''')
finish()
import numpy as np, contourpy, cv2
def curve(m,Y,X=3.9,bot=-2.05):
 a,b,c,d=np.square(m);h=a+b+c+d
 A,B,C=[9*(a*x-y*z)*(a+x-y-z)/h**3 for x,y,z in [(b,c,d),(c,b,d),(d,b,c)]]
 add('% Eq. (67.10) with relative masses '+str(m)+' and h scaled to 3.')
 x=np.linspace(-X,X,704);y=np.linspace(bot,Y,650)
 xx,t=np.meshgrid(x,y);s=(3-t+sqrt(3)*xx)/2;u=3-t-s
 ct=contourpy.contour_generator(x=x,y=y,z=s*t*u-A*s-B*t-C*u)
 for line in ct.lines(0):
  if number==9 and np.linalg.norm(line[0]-line[-1])<.001:continue
  pts=cv2.approxPolyDP(line.astype('float32'),.002,False)[:,0]
  px,py=line.mean(axis=0)
  print(number,px.round(2),py.round(2),line[[0,-1]].round(2).tolist())
  if py>2.7:branch(list(map(tuple,pts)),[],'FieldTeal')
  elif abs(px)<.4:branch(list(map(tuple,pts))+[tuple(pts[0])],[],"AngleInk")
  else:
   extra=[(np.sign(px)*X,bot)]
   branch(list(map(tuple,pts)),extra,'BodyBlue')
 if number==9:
  add(r'\draw[guide] '+path([((-3*(A+C)+v*(A+C-2*B))/sqrt(3)/(A-C),v) for v in (bot,Y)])+';')
 return h
start(9,.78)
for j,m in enumerate([(4,3,2,1.94),(5.2,3.75,2.6,.48)]):
 add(r'\begin{scope}[xshift=%scm]'%(j*9.65))
 curve(m,5.25)
 add(r'''\mandelaxes{u}{s}{t}{5.25}
\node[channel] at (-.15,4.93) {II};
\node[channel] at (3.65,-1.34) {I};
\node[channel] at (-3.4,-.63) {III};''')
 add(r'\node[align=center] at (0,-1.7) {$c'+('>0' if not j else '<0')+r'$\\[2pt]('+('b' if j else 'a')+')};')
 add(r'\end{scope}')
finish()
start(10,.94)
h=curve((5,1,1,1),4.95)
a=36*3/h
add(r'''\mandelaxes{u}{s}{t}{4.95}
\node[channel] at (0,4.58) {II};
\node[channel] at (3.54,-.96) {I};
\node[channel] at (-3.54,-.96) {III};
\node[channel] at (0,1) {IV};''')
add(r'\draw[guide] (-1.85,%.5f)--(1.85,%.5f) node[right] {$t=(m+\mu)^2$};'%(a,a))
for v,lab in [(1,'s'),(-1,'u')]:
 add(r'\draw[guide] '+path([(v*(2*a-3+y)/sqrt(3),y) for y in [-2.15,1.1]])+r' node[above] {$'+lab+r'=(m+\mu)^2$};')
finish()
start(12,1.04)
m=2.15
h=curve((m,0,m,1),6.78,4.8,-2.25)
a=(m+1)**2*3/h;b=4*m*m*3/h;c=-m/(m+1)*3/h
add(r'''\draw[Guide] (-2.18238,6.78) node[above left] {$u=0$}--(3.03,-2.248) (2.18238,6.78) node[above right] {$s=0$}--(-3.03,-2.248);
\draw[Guide] (-4.83,0)--(4.83,0) node[above right] {$t=0$};
\node[channel,circle,draw] at (0,6.32) {$t$};
\node[channel,circle,draw] at (3.72,-1.17) {$s$};
\node[channel,circle,draw] at (-3.72,-1.17) {$u$};'''.replace('mandelaxes','mandelwide'))
add(r'\draw[guide] (-2.3,%.5f)--(2.3,%.5f) node[right] {$t=4m^2$};'%(b,b))
add(r'\draw[guide] (-4.8,%.5f)--(4.8,%.5f) node[below right] {$t=-\dfrac{m\mu^2}{m+\mu}$};'%(c,c))
for v,lab in [(1,'s'),(-1,'u')]:
 add(r'\draw[guide] '+path([(v*(2*a-3+y)/sqrt(3),y) for y in [-2.4,1.17]])+r' node[above] {$'+lab+r'=(m+\mu)^2$};')
finish()
