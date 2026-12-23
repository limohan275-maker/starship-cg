from model import *
cuts=[0,4,6,8,10,12,14,16,17,18,26,30,34,38,41,43,45,46,48,50,54,58,62,65,68,70,74,78,80,82,85,90,94,97,100,102,105,108,110,112,114,122,128,132,136,139,142,144,148,150,154,164]
def sat(x):return min(1.,max(0.,x))
def sm(x):
 x=sat(x);return x*x*(3.-x*2.)
def scene(t):
 b=t*104/60
 i=max(j for j,x in enumerate(cuts[:-1]) if x<=b)
 k=cuts[i];u=(b-k)/(cuts[i+1]-k);v=sm(u);l=lambda a,z:a+(z-a)*u
 s=dict(space=0.,alt=.1,sea=0.,sky=0,sunset=1.,sun=V(.4,1,.114),earthTurn=.46,travel=(t*8,0.),power=0.,stage=0.,wide=0.,entry=0.,vent=0.,climb=0.,vapor=0.,mach=0.,cloudPass=0.,drift=t*5,exposure=.89,glare=.64,top=Z,steer=0.,show=True,cap=True,pad=False,arms=51.,openarm=.29,bank=0.,flaps=.098,night=0.,heat=0.,fleck=0.,count=4200,soot=0.,poster=0.,film=1.45,fade=sm(t/.41),title=(0.,0.,0.),flash=0.,radius=78.,rocket=T(),upper=T(Z*71.5))
 def camera(e,q,f=33,r=0,ap=0.,aim=1.):
  e=np.array(e);q=np.array(q,float)
  s.update(eye=e,target=q,fov=f,roll=r,focus=np.linalg.norm(q-e)*aim,aperture=ap,aim=q)
 def orbit(z,r,h,a,f,roll=0,ap=0,offset=O):
  camera(polar(a)*r+Z*h+offset,Z*z+offset,f,roll,ap)
 def shake(size):
  s['target']+=size*V(sin(t*52.)+.38*sin(t*133.),cos(t*65.),sin(t*73.)*.61)
 if k<18:
  s.update(night=.84,exposure=.67,glare=.21,sky=3,sun=V(-1,.25,.22),radius=14.)
  if k==0:
   s.update(space=1.,alt=166.,show=False,upper=T(-Z*0,R(Y,1.53)@rot(1.57)),night=.0,exposure=.57,sun=V(.98,.423,-.174),glare=.53,radius=39.)
   camera((-8+11*u,-10+2*u,10-5*u),(24,0,1),34,-13+5*u)
  if k==4:
   s.update(night=.05,sun=V(.7,-.74,.11),exposure=1.31)
   camera((6.95,-3.5,92+5*u),(4.24,-.64,94+5*u),27,-32,.013)
  if k==6:
   s.update(night=.19,sun=V(.58,.83,.23))
   camera((10.+2*u,-9.,63.2+2*u),(4.,-5.3,66.33),32,18,.006)
  if k==8:
   s.update(night=.24,sun=V(.81,.68,.13))
   camera((6.5,-8.+4*u,68.12),(3.2,-3.2,70.),28,-12,.007)
  if k==10:
   s.update(night=.23,sun=V(.8,-.3,.37))
   camera((11.8,8.6,91+5*u),(3.,.5,108.),32,-48,.007)
  if k>=12:
   s.update(cap=False,night=.54,exposure=.92,top=Y)
   if k==12:camera((2.74-u,-3.,-1.12),(1.8-u,-2.47,.59),51,-17+21*u,.012,.76)
   if k==14:camera((0,-3.95+2.4*u,-5.4),(0,0,0),46,14-19*u,.003)
   if k==16:camera((0,-.18,-12.8+4*u),(0,0,0),48,-5-10*u)
   if k==17:camera((0,-.86,-2.4+2.21*v),(0,-.86,.4),45,-15-26*u,.005);s['fade']*=1-sm((u-.46)*2.)
 elif k<50:
  s.update(pad=True,vent=.68,sky=0,sun=V(.835,.68,.076),sunset=1.,exposure=.71,night=.21,arms=52.,openarm=.34)
  if k==18:
   s.update(fade=sm(u*4.),glare=.83)
   camera((-193.+66*u,-205.+15*u,6+26*u),(0,5,58),35+7*u,-2.5+2.5*u)
  if k==26:
   s.update(radius=24.,fleck=.48,night=.14,sun=V(.81,.64,.13))
   camera((18-6*u,-12,107-6*u),(0,0,103+6*u),38,-29+15*u,.004)
  if k==30:
   s.update(sky=3,sun=V(.6,-.8,.19),radius=46.,fleck=.36)
   camera((9,-19.+5*u,146.-19*u),(-1.,1.,93+10*u),40,18-28*u,.006,.76)
  if k==34:
   s.update(sky=1,sun=V(-.48,.85,.167),radius=30.,vent=1.,fleck=.49)
   camera((12+4*u,-18,49+17*u),(1,-1.,65+5*u),34,-13+19*u,.005)
  if k==38:
   s.update(sky=1,sun=V(-.59,.86,.24),vent=.27,radius=54.)
   camera((-9-4*u,-16,13+20*u),(-1,1,68+27*u),45,-21+15*u)
  if k==41:
   s.update(radius=14.,sun=V(.64,-1,.24),fleck=1.)
   camera((11,-7,71+3*u),(3.,0.,73.-4*u),29,-26,.008)
  if k==43:
   camera((53-9*u,-57,62+25*u),(0,0,57+7*u),58,-21+15*u)
  if k==45:
   camera((9,-14,3),(0,0,2+2*u),32,-19)
  if k==46:
   s.update(sky=3,sun=V(-.79,.92,.12),radius=45.)
   camera((23.-u,-14,103+3*u),(0.,0.,109),35,-16+5*u)
  if k==48:
   s.update(top=Y,vent=.17,power=sm((u-.14)*1.37),exposure=.26,night=.82)
   camera((0,-1.,-10+3*u),(0,0,.1),55,-9+14*u)
   s['flash']=sm((u-.901)*10.)*1.42
 elif k<82:
  s.update(exposure=.645,power=1.,sky=1,sun=V(-.42,.87,.21),sunset=.68)
  if k<62:
   age=t-50*60/104
   h=2.92*age*age
   s.update(pad=True,vapor=1.,climb=age*1.88+2.45,vent=.29*sat(1.-age/4.),fleck=sm(1.-age*.17),openarm=.44,sky=0,sun=V(.83,.68,.078),sunset=1.,exposure=.51)
   s.update(rocket=T(Z*h),upper=T(Z*(71.5+h)))
   if k==50:
    camera((-42+7*u,-58,2+5*u),(0,0,9+h*.92),38,-6+7*u)
    s.update(flash=1.4*sm(1.-age*4.),glare=.42)
   if k==54:
    camera((-261+29*u,-168-16*u,26+19*u),(0,4,54+h*.66),39,-1.6+2*u)
   if k==58:
    s.update(sky=1,sun=V(.68,-.79,.19),glare=.28,radius=42.,vapor=.0)
    camera((24+9*u,-24,142+u*10),(0,0,h+52.+11*u),43,11+22*u)
   shake(.125+age*.015)
  else:
   s.update(alt=l(1.4,2.2),count=1300,fleck=.41,sunset=.28,sky=2,sun=V(.68,-.51,.66))
   if k==62:
    camera((-15+9*u,-21,134-12*u),(0,0,64+7*u),46,19-31*u)
    s.update(alt=l(1.4,2.9),travel=(300+t*2.,-165+t*1.2))
   if k==65:
    camera((87,-138+48*u,-56.-14*u),(0,0,43+21*u),48,26-15*u)
    s.update(alt=l(3.,4.9),cloudPass=sm((u-.71)*3.5),glare=.21,sun=V(-.29,.86,.78))
   if k==68:
    camera((22+4*u,12,78-39*u),(0,0,97-35*u),52,-31+21*u)
    s.update(alt=l(5.,8.),mach=.78,cloudPass=sm(1.-u*3.6),count=3100,fleck=.68)
   if k==70:
    camera((-213+61*u,135.-46*u,7-84*u),(0,0,39+11*u),43,-43+8*u)
    s.update(alt=l(10.,18.),mach=.83*sm(1.-u),wide=.19,sky=2,sunset=.23,space=.45+.31*u,sun=V(-.57,-.34,.68),fleck=0.)
   if k==74:
    m=R(Y,.71+.32*u)@rot(1.57)
    s.update(rocket=T(O,m),upper=T(m@Z*71.5,m),alt=l(24.,47.),space=.94,wide=.58,exposure=.59,sun=V(.51,-.61,.49),fleck=0.)
    camera(m@V(-33.,6,-66+18*u),m@V(0,0,33),49,21-24*u)
   if k==78 or k==80:
    m=R(Y,1.18+.08*(b-78)/4.)@rot(1.57)
    s.update(rocket=T(-71.5*m[:,2],m),upper=T(O,m),alt=62.+(b-78)*2,space=1.,wide=.81,sun=V(-.65,-.25,.59),fleck=0.)
    if k==78:
     camera((-48.+26*u,-132+14*u,44.-21*u),(0.,0,0),37,6-6*u)
    if k==80:
     camera((5-6*u,-18-3*u,7.),(-2.,0,0),30,-18+7*u,.004)
     s.update(radius=19.,stage=sm((u-.69)*3.2),flash=.78*sm((u-.87)*7.7))
    s.update(power=1.-.65*sm((b-79)*.6),entry=2.*sm((b-79)*.65))
   shake(.083 if k<74 else .024)
 elif k<97:
  time=(b-82)*60/104
  axis0=R(Y,1.26)@rot(1.57)
  A=axis0[:,2]
  gap=2.*time+4.45*time*time
  m=R(Y,1.26+.074*time)@rot(1.57+.08*time)
  turn=sm((time-.61)/5.6)
  r=R(Y,1.26-2.59*turn)@rot(1.57+turn*.65)
  origin=-A*35.75-r[:,2]*35.75
  tip=A*gap
  s.update(rocket=T(origin,r),upper=T(tip,m),space=1.,alt=73.+time*2.2,stage=1.,power=.31+.47*sm((time-3.)/1.1),wide=.88,entry=2.-sm((time-3.)/1.1),count=1020,fleck=.67*sm(1.-time*.26),steer=.14,sun=V(-.46,-.74,.51),exposure=.57)
  if k==82:
   camera((-4+17*u,-24-15*u,7.+9*u),tip*.44,32+8*u,-11+12*u)
   s.update(radius=32.,flash=.62*sm(1.-u*7.))
  if k==85:
   camera((9.+34*u,-165-39*u,76-32*u),tip*.42-11*u*Z,34+6*u,13-15*u)
  if k==90:
   camera(tip+m@V(-14.,9.,27+7*u),tip+m@V(0.,1.,-7.),52,19-21*u)
   s.update(radius=44.,fleck=.0)
  if k==94:
   camera((-32,-138+39*u,36-27*u),-A*35.75,45,-21+28*u)
   s.update(cap=False,stage=0.,fleck=0.)
 elif k<114:
  s.update(cap=False,steer=.164,soot=.58,sky=1,sun=V(.62,-.38,.39),exposure=.76,sunset=.64)
  if k==97:
   s.update(alt=l(44.,29.),space=.92,wide=.53,exposure=.68)
   camera((54-17*u,11+19*u,92.-9*u),(0,0,28),50,19-39*u)
  if k==100:
   s.update(alt=l(13.,7.),space=.38,sky=2,cloudPass=sm((u-.71)*3.4))
   camera((14,7+9*u,59+14*u),(1.,0,64),42,-16-21*u)
  if k==102:
   s.update(alt=l(3.,1.2),sky=2,cloudPass=sm(1.-u*2.6),power=sm(u*3.1),entry=1.,sunset=.12)
   camera((-66+22*u,-109+19*u,-64.+42*u),(0,0,14+8*u),47,9-11*u)
  if k>=105:
   d=max(0.,(112.-b)*60/104); h=31.+7.3*d*d
   s.update(rocket=T(Z*h),pad=True,arms=95.51,openarm=-.012+.46*sm(d*.39),power=(.73+.27*sm(d-1.4))*sm(d*1.65),entry=2.-sm((d-2.1)*1.25),vapor=.61*sm(1.-d*.29),climb=5.-d,sky=3,sun=V(-.56,-.81,.18),exposure=.615,steer=.042*sm(d),sunset=1.)
   if k==105:
    camera((171,-122,21+22*u),(0,4,64.+h*.32),46,4.-5*u)
   if k==108:
    camera((-26-13*u,-36,143-12*u),(0.,1.,h+49.),51,16-8*u)
   if k==110:
    s.update(radius=26.)
    camera((19-4*u,-18,97.+4*u),(4.,0,h+64.5),31,-12+9*u,.005)
   if k==112:
    camera((-148.-11*u,-49.,54+8*u),(0,6,73),51,-2+3*u)
   shake(s['power']*.087)
 else:
  s.update(show=False,space=1.,alt=183.,sun=V(.15,-.94,.26),exposure=.645,travel=(t*8.55+40.,-64.),radius=42.)
  if k==114:
   m=R(Y,1.49+.057*u)@rot(2.22+.58*u)
   s.update(upper=T(-m[:,2]*25,m),sun=V(.51,-.82,.18-.33*u),alt=188.-12*u,exposure=.75)
   camera((-59+88*u,-76+23*u,32-18*u),(2.,1.,.65),32+3*u,14-23*u)
  if k==122:
   m=R(Y,1.59)@rot(1.83+.54*u)
   s.update(upper=T(-m[:,2]*25,m),sun=V(.91,.37,-.219),alt=164.-27*u,glare=.84,exposure=.62)
   camera((-71+42*u,-41.+30*u,25.-13*u),(10,0,-1.),29,-11+17*u)
  if k==128:
   m=R(Y,1.34)@rot(1.04-.14*u)
   s.update(upper=T(-m[:,2]*25,m),sun=V(-.24,-.86,-.17),alt=109.-24*u,heat=.036+.79*v,flaps=.31,bank=.16*u,exposure=.56,fleck=.51*v,count=830)
   camera((43+9*u,-61+5*u,8.+12*u),(3,0,0),31,-4-24*u)
  if k==132:
   m=R(Y,1.32)@rot(1.37+.4*u)
   s.update(upper=T(O,m),heat=1.03,alt=l(76.,56.),fleck=.55,count=1160,flaps=.53+.12*u,bank=.18-.19*u,sun=V(.13,.45,-.22),exposure=.51,radius=25.)
   camera(m@V(-17.+3*u,13.,44.-31*u),m@V(-3.,0.,35-28*u),44,-18+16*u,.003)
   shake(.042)
  if k==136:
   m=R(Y,1.26)@rot(1.04+.24*u)
   s.update(upper=T(-m[:,2]*25,m),heat=1.32-.57*u,alt=l(49.,32.),fleck=.73,count=1340,flaps=.59,bank=-.19*u,sun=V(-.69,.55,-.17),exposure=.51)
   camera((17-54*u,-132+21*u,45.-22*u),(-32+29*u,0,0),31,24-13*u)
   shake(.117)
  if k==139:
   m=R(Y,1.43)@rot(1.16+.35*u)
   s.update(upper=T(-m[:,2]*25,m),heat=.42*sm(1.-2.7*u),alt=l(23.,9.),flaps=.44,bank=-.15+.26*u,sun=V(-.46,-.71,.42),sky=2,space=.94-.46*u,cloudPass=sm((u-.49)*2.2))
   camera((-21+32*u,-43,61.-21*u),(0,0,1),36,34-41*u)
  if k==142:
   m=R(Y,1.51)@rot(1.72-.25*u)
   s.update(upper=T(O,m),space=0.,alt=1.6,sky=1,sun=V(-.65,.58,.2),flaps=.36+.73*v,bank=.11-.23*v,cloudPass=sm(1.-u*2.9))
   camera(m@V(-16.,13+2*u,19+4*u),m@V(-4,0,10.),40,-26+38*u)
  if k>=144:
   d=(150-b)*60/104
   ang=1.53*sm((d-.84)/2.33)-.073*sm(-d/2.65)
   m=R(Y,ang)@rot(2.89-1.16*sm(d/3))
   h=1.+7.4*d+7.92*d*d if d>=0 else 1.-4.3*(1.-math.exp(1.9*d))+.32*sin(4.2*d)
   p=Z*h
   s.update(upper=T(p,m),sky=0,sea=1.,alt=.1,space=0.,sun=V(.397,1.,.053),stage=sm((3.31-d)*2.45)*sm((d+.36)*3.1),flaps=.11+.96*sm(d*.49),vapor=sm((1.07-d)*1.71),climb=max(0.,1.09-d)*1.52,exposure=.61,fleck=.47*sm((.69-d)*2.),count=8300,glare=.64)
   if k==144:
    camera((24-32*u,-136+18*u,11.+15*u),p+m[:,2]*21,37-4*u,6-7*u)
    shake(.064)
   if k==148:
    camera((14-4*u,-31.-3*u,6.+3*u),p+Z*4.1,44,-9+8*u)
    shake(.057)
   if k==150:
    camera((.0,-116-13*u,5.6-2*u),(0.,0.,20.-3*u),33+3*u,-1+1.*u)
    s.update(flash=.36*sm(1.-u*7.))
   if k==154:
    s.update(title=(0.,0.,sm((u+.02)*4.7)*sm((1.-u)*4.4)),fade=0.,vapor=0.,fleck=0.,sea=0.,cap=False)
    camera((0,-120,7),(0,0,20))
 return s






