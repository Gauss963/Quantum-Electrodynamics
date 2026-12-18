from config import *
lines=json.loads((root/'lines.json').read_text())
for n in range(663,667):
 out=[]
 for x,y,w,h,t in lines[n-1]:
  t=t.strip()
  if t in ['Index','INDEX','649','650','651','652','Scattering—Continued']:continue
  k=round((x-(23 if x<200 else 214.5))/8)
  if t in ('449-55','405-6','cles'):
   out[-1]=out[-1].replace('¬','')+(' ' if t!='cles' else '')+t
   continue
  for a,b in [('161^$','161-4'),('^10','-40'),('-4099','-409'),('389-403','389-413'),('389^113','389-413'),('438^f4','438-44'),('M0ller','Møller'),('Kallen','Källén'),('Weizsacker','Weizsäcker'),('Schrodinger','Schrödinger'),('spin-2 particle','spin-HALF particle'),('spin-i particle','spin-THREEHALVES particle'),('spin-1 particle','spin-ONE particle'),('spin-0 particle','spin-ZERO particle'),('“',chr(96)*2),('”',"''"),('’',"'"),('26-9,106','26-9, 106'),('58,317','58, 317'),('119n','119 n'),('M j','Mj'),('Ej','$Ej$'),('Mj','$Mj$'),('CPT theorem','$CPT$ theorem')]:t=t.replace(a,b)
  out.append(k*' '+t)
 (root/f'i{n}').write_text('\n'.join(out))
