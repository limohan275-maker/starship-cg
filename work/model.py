import numpy as np, math, random
from math import sin,cos,pi,sqrt
from PIL import Image,ImageFont,ImageDraw
from functools import lru_cache
from pathlib import Path
V=lambda *a:np.array(a,dtype='f')
X,Y,Z=np.eye(3,dtype='f')
def norm(v):return v/np.linalg.norm(v)
def R(axis,a):
 x,y,z=axis;c,s=cos(a),sin(a)
 return c*np.eye(3)+(1-c)*np.outer(axis,axis)+s*V([0,-z,y],[z,0,-x],[-y,x,0])
def T(p=(0,0,0),r=None):
 a=np.eye(4,dtype='f');a[:3,3]=p
 if r is not None:a[:3,:3]=r
 return a
def rot(a):return R(Z,a)
def axis(v):
 z=norm(v);x=norm(np.cross(Y if abs(z[1])<.9 else X,z));return np.stack([x,np.cross(z,x),z],axis=1)
def polar(a):return V(sin(a),-cos(a),0)
def angles(n,d=0):return [i*(2*pi/n)+d for i in range(n)]
# 1 ceramic, 2 carbon, 3 titanium, 4 steel, 5 charcoal, 6 bronze, 7 lamp, 8 red, 9 warm, 10 cold, 11 pad, 12 nozzle, 13 insulator, 14 piping, 15 fairing
@lru_cache(None)
def circle(n):
 a=np.arange(n+1)*2*pi/n
 return np.stack([np.sin(a),-np.cos(a),a*0],axis=1).astype('f')
cube=np.array([[a,b,c] for c in [-1,1] for b in [-1,1] for a in [-1,1]])*.5
inds=np.array([[0,1,3,2],[6,7,5,4],[0,4,5,1],[3,7,6,2],[2,6,4,0],[1,5,7,3]])
ix=[0,1,2,0,2,3]
class G:
 def __init__(self): self.data=[]
 def add(self,v,n,m):
  v=np.reshape(v,(-1,3));a=np.empty((len(v),7),'f');a[:,:3]=v;a[:,3:6]=np.broadcast_to(n,v.shape);a[:,6]=m;self.data.append(a)
 def box(self,p,d,m,r=None):
  v=cube*d
  n=V(-Z,Z,-Y,Y,-X,X)
  if r is not None:v=v@r.T;n=n@r.T
  self.add(v[inds[:,ix]]+p,n.repeat(6,axis=0),m)
 def beam(self,a,b,w,m,h=None):
  a,b=V(*a),V(*b);self.box((a+b)*.5,(w,h or w,np.linalg.norm(b-a)),m,axis(b-a))
 def lathe(self,p,prof,m,n=40,r=None):
  # radius,height; traces bottom to top
  ci=circle(n);p=np.array(p)
  if r is None:e=Z
  else:ci=ci@r.T;e=r[:,2]
  for (a,z),(b,w) in zip(prof,prof[1:]):
   u=p+a*ci+z*e;v=p+b*ci+w*e
   normal=((w-z)*ci+(a-b)*e)/math.hypot(a-b,w-z)
   self.add(np.stack([u[:-1],u[1:],v[1:],u[:-1],v[1:],v[:-1]],axis=1),normal[np.arange(n)[:,None]+[0,1,1,0,1,0]].reshape(-1,3),m)
 def cyl(self,p,a,b,h,m,n=48,cap=False):
  q=[(a,b),(a,h)]
  if cap:q=[(0,b)]+q+[(0,h)]
  self.lathe(p,q,m,n)
 def rod(self,a,b,w,m,n=8):
  a,b=V(*a),V(*b);self.lathe(a,[(w,0),(w,np.linalg.norm(b-a))],m,n,axis(b-a))
 def path(self,points,w,m,n=8):
  for a,b in zip(points,points[1:]): self.rod(a,b,w,m,n)
 def panel(self,points,d,m):
  pts=np.asarray(points);n=norm(np.cross(pts[1]-pts[0],pts[2]-pts[0]))
  if np.dot(n,d)<0:n=-n
  for i in range(1,len(pts)-1):
   t=pts[[0,i,i+1]]
   self.add(t+d,n,m);self.add(t,-n,m)
  for a,b in zip(pts,np.roll(pts,-1,axis=0)):
   self.add(np.array([a,b,b+d,a,b+d,a+d]),norm(np.cross(b-a,d)),m)
 def merge(self,g,p=(0,0,0),r=np.eye(3)):
  a=g.arr().copy();a[:,:3]=a[:,:3]@r.T+p;a[:,3:6]=a[:,3:6]@r.T;self.data.append(a)
 def arr(self):
  if len(self.data)>1:self.data=[np.concatenate(self.data)]
  return self.data[0]

O=V(0,0,0)
# Raptor bell and feed hardware
def bell(vac=False,full=True):
 g=G();n=48 if full else 20
 pr=[(.635,0),(.631,.04),(.61,.18),(.56,.41),(.46,.69),(.32,.95),(.197,1.11),(.183,1.195),(.24,1.31),(.244,1.54)]
 if vac:pr=[(1.178,0),(1.17,.12),(1.122,.39),(1.04,.71),(.895,1.045),(.68,1.42),(.485,1.67),(.27,1.87),(.18,2.),(.235,2.16),(.24,2.38)]
 g.lathe(O,pr,12,n)
 g.lathe(O,[(r-.019,z) for r,z in pr[::-1]]+[pr[0]],18,n)
 g.cyl(O,.19,pr[-3][1],pr[-2][1],16,n,True)
 for i,(r,z) in enumerate(pr[:-1]):
  if not full and i>1:break
  g.lathe(O,[(r-.001,z),(r+.012,z+.006),(r+.012,z+.024),(r-.009,z+.03)],4 if i%3 else 6,n)
 if full:
  for i,a in enumerate(angles(5)):
   u=polar(a);v=polar(a+pi/2);h=pr[-1][1]
   g.path([u*.376+Z*(h-.55),u*.396+Z*(h-.37),u*.398+Z*h,u*.27+Z*(h+.12),u*.28+Z*(h+.37)],.059,4 if i%2 else 6,8)
   g.cyl(.398*u,.077,h-.15,h-.113,3,10)
   g.cyl(.31*u,.123,h+.06,h+.46,3,10,True)
 return g
def engines(full=True):
 g=G();b=bell(False,full)
 for n,r,offset in [(20,3.84,0),(10,2.25,pi/10),(3,.86,0)]:
  for a in angles(n,offset):g.merge(b,polar(a)*r,rot(a))
 return g
def low():return engines(False)
def shell(g,r,z,w,mat):
 g.lathe(O,[(r-.07,z+.5),(r-.07,z),(r,z),(r,w),(r-.07,w),(r-.07,w-.9)],mat,160)
 for h in np.arange(z+.12,w,1.82):
  g.lathe(O,[(r-.001,h-.012),(r+.013,h),(r-.001,h+.012)],4,112)
def booster():
 g=G()
 shell(g,4.5,.52,68.35,1)
 g.cyl(O,4.46,1.75,2.1,5,96,True)
 g.lathe(O,[(4.49,68.3),(4.15,68.6),(3.,69.3),(1.5,69.86),(0.,70.)],3,96)
 for z,h,m in [(.44,.21,5),(.64,.15,4),(3.18,.1,4),(65.46,.26,3),(67.95,.38,5),(68.3,.31,4),(71.06,.44,4),(70.91,.14,5)]:
  shellR=4.53;g.lathe(O,[(4.4,z),(shellR,z),(shellR,z+h),(4.4,z+h)],m,128)
 for i,a in enumerate(angles(48)):
  u=polar(a);r=rot(a)
  g.box(u*4.42+Z*69.8,(.108,.21,2.52),4,r)
  for z in (68.72,70.85):g.box(u*4.42+Z*z,(.21,.22,.24),3,r)
  g.box(u*4.5+Z*2.09,(.085,.074,2.45),3,r)
  if i%3==0:
   g.box(u*4.54+Z*3.29,(.46,.36,.44),5,r)
   g.box(u*4.55+Z*3.49,(.48,.36,.086),4,r)
 for a in angles(4):
  u=polar(a);v=polar(a+pi/2);r=rot(a)
  g.box(u*4.58+Z*8.28,(1.63,.725,14.98),3,r)
  for j in [-1,1]:
   g.box(u*4.93+v*j*.71+Z*8.28,(.065,.07,14.93),4,r)
   g.beam(u*4.91+v*j*.71+Z*15.68,u*4.34+v*j*.71+Z*18.8,.06,4)
  g.box(u*4.643+Z*17.18,(1.55,.13,3.25),3,r@R(X,-.194))
  for z in np.arange(1.,15.8,1.58):g.box(u*4.94+Z*z,(1.58,.046,.056),5,r)
  for j in range(3):
   p=u*4.55+v*(j-1)*.23
   g.cyl(p,.088,17,65.42,4,10)
  for z in np.arange(18.,65.,1.82):g.box(u*4.572+Z*z,(.76,.24,.074),3,r)
  g.box(u*4.77+Z*64.98,(.7,1.09,.48),3,r)
  g.box(u*4.81+Z*64.67,(.76,1.14,.13),5,r)
 for a in angles(4,pi/4):
  u=polar(a)
  g.box(u*4.45+Z*66.54,(1.36,.79,2.21),5,rot(a))
  g.rod(u*4.42+Z*66.56,u*5.67+Z*66.56,.44,3,24)
 return g
def spent():
 g=booster();a=g.arr().reshape(-1,3,7);g.data=[a[(np.max(a[:,:,2],axis=1)<68.64)|((a[:,0,6]==3)&(np.max(np.linalg.norm(a[:,:,:2],axis=2),axis=1)<=4.501))].reshape(-1,7)];return g
def grid():
 g=G();p=V(0,-2.32,0)
 for i in range(12):
  x=(i-5.5)*.46
  g.box(p+X*x,(.12 if i in (0,11) else .047,4.64,.81),3)
  for j in [-1,1]:g.box(p+X*x+Z*j*.405,(.078,4.64,.023),4)
 for i in range(11):
  y=-.464*i
  g.box((0,y,0),(5.18,.12 if i in (0,10) else .052,.82),3)
  for x in [-2.53,2.53]:g.box((x,y,0),(.18,.13,.86),5)
 for j in [-1,1]:
  g.beam((j*2.55,0,.35),(j*.39,.59,.35),.15,4)
  g.box((j*.79,-2.32,0),(.135,4.65,.87),3)
 return g
def wing(front):
 g=G()
 # symmetrical swept flaps, dark thermal side and metal spine
 pts=[(-1.95,-.75),(3.84,.38),(3.84,3.81),(1.08,9.37),(-1.66,10.82)] if front else [(-.55,-.6),(4.74,-.6),(4.74,6.61),(1.1,15.87),(-.48,16.45)]
 for y,m,d in [(-.31,2,.124),(-.186,3,.428)]:
  g.panel([(x,y,z) for x,z in pts],V(0,d,0),m)
 for (x,z),(w,h) in zip(pts,pts[1:]+pts[:1]):
  g.rod((x,-.06,z),(w,-.06,h),.303,2,12)
  g.rod((x,.215,z),(w,.215,h),.071,4,10)
 for i in range(1,9):
  x=i*.426
  h=(9.36-2.02*(x-1.08)) if front else (15.87-2.54*(x-1.1))
  h=min(h,9.62 if front else 15.9)
  g.box((x,.244,(h+.34)*.5),(.034,.06,h-.34),4)
 h=9.5 if front else 16.3
 g.cyl(O,.42,0,h,3,32,True)
 for z in np.arange(.1,h,.93):
  g.cyl(O,.44,z,z+.11,5,28)
  g.box((.18,.315,z),(.54,.28,.23),4)
 return g
def aft():return wing(False)
def fore():return wing(True)
def starship():
 g=G();shell(g,4.5,0.,31.8,15)
 def rad(x):return 4.5*max(0,1.-x**2.28)**.684
 prof=[(rad(x),31.8+18.4*x) for x in np.linspace(0,1,65)]
 g.lathe(O,prof,15,160)
 for i in (0,1,2):
  p=polar(2*pi*i/3)*2.83
  g.merge(bell(True),p)
  g.merge(bell(),polar(2*pi*i/3+pi/3)*.954)
 g.cyl(O,4.44,2.39,2.6,5,96,True)
 for a in angles(36):
  u=polar(a);r=rot(a)
  g.box(u*4.292+Z*1.27,(.24,.18,2.5),3,r)
  g.box(u*4.478+Z*.183,(.33,.071,.23),5,r)
 g.cyl(O,4.517,0,.09,5,128)
 for j in (-1,1):
  for i in range(4):
   p=V(j*(4.415-.051*i),.99+.232*i,0)
   p=p/normLength(p)*4.52
   g.cyl(p,.061,3.5,32.,4,10)
  for z in np.arange(4,32,1.82):
   g.box((4.33*j,1.36,z),(.21,.94,.083),3,rot(j*.31))
  for z in (1.52,5.2,12,15.4,34.9,37.1,39.57):
   g.box((j*(4.41 if z<35 else 3.923),.21,z),(1.14,.86,.72),5)
  for z in (17.,28.):
   u=polar(j*2.28);g.lathe(u*4.495+Z*z,[(.24,0),(.24,.066),(.17,.102),(.0,.104)],3,24,axis(u))
 for a in [pi-.12,pi+.12]:
  g.cyl(polar(a)*4.49,.074,1.,31.6,4,12)
 return g
normLength=np.linalg.norm
