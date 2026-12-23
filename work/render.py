import moderngl as gl, numpy as np,cv2,time,os,sys
from sets import *
import shots
os.environ['OPENBLAS_NUM_THREADS']='1'
cv2.setNumThreads(3)
def read(p):return Path(p).read_text(encoding='utf8')
def uni(prog,k,v):
 if k not in prog:return
 if isinstance(v,np.ndarray):
  if v.ndim==2:prog[k].write(v.astype('f').T.tobytes())
  else:prog[k].value=tuple(float(x) for x in v)
 elif isinstance(v,(tuple,list)):prog[k].value=tuple(float(x) for x in v)
 else:prog[k].value=v if isinstance(v,int) else float(v)
class Film:
 def __init__(self,w,h,quality=1):
  self.w,self.h=w,h;self.asp=w/h
  self.ctx=ctx=gl.create_standalone_context(require=430)
  print('GL',ctx.info['GL_RENDERER'],flush=True)
  self.q=quality
  self.program={};self.full={}
  for k in ['shadow','mesh','world','fx','combine','blur','finish','accum','copy','ice']:
   vs=k+'.vert' if k in ('mesh','shadow','ice') else 'full.vert'
   f='void main(){}' if k=='shadow' else read(k+'.frag')
   p=ctx.program(vertex_shader=read('lib.glsl')+read(vs),fragment_shader=read('lib.glsl')+f)
   self.program[k]=p
   if vs in ('full.vert','ice.vert'):self.full[k]=ctx.vertex_array(p,[])
  self.objects={}
  for j,fun in enumerate([booster,starship,grid,aft,fore,tower,chop,spent,engines,low],1):
   ar=fun().arr();vbo=ctx.buffer(ar)
   self.objects[j]={'mesh':ctx.vertex_array(self.program['mesh'],[(vbo,'3f 3f 1f','pos','normal','kind')]),'shadow':ctx.vertex_array(self.program['shadow'],[(vbo,'3f 16x','pos')])}
  ss=4096 if quality else 1536
  self.shadow=ctx.depth_texture((ss,ss));self.shadow.compare_func='<='
  self.shadow.repeat_x=self.shadow.repeat_y=False
  self.sm=ctx.framebuffer(depth_attachment=self.shadow)
  self.fb={};self.tex={}
  for k,scale in [('geo',1),('world',1),('fx',1.25 if quality else 2),('main',1),('a1',2),('b1',2),('a2',4),('b2',4),('a3',8),('b3',8),('a4',16),('b4',16),('ax',8),('bx',8),('end',1),('total',1),('swap',1)]:
   size=(int(w/scale),int(h/scale))
   t=ctx.texture(size,4,dtype='f1' if k=='swap' else 'f2')
   t.repeat_x=t.repeat_y=False
   self.tex[k]=t;self.fb[k]=ctx.framebuffer([t],ctx.depth_renderbuffer(size) if k=='geo' else None)
  self.tex['geo'].filter=gl.NEAREST,gl.NEAREST
  def imageTex(x):
   sh=x.shape;t=ctx.texture((sh[1],sh[0]),sh[2] if x.ndim==3 else 1,x.tobytes(),dtype='f2' if x.dtype==np.float16 else 'f1')
   t.build_mipmaps();return t
  self.tex['shadowTex']=self.shadow
  self.tex['paint']=imageTex(np.zeros((1,1,4),'u1'))
  self.tex['paint'].anisotropy=8.
  self.tex['txt']=imageTex(np.array(Image.open('titles.png')) if Path('titles.png').exists() else np.zeros((16,16,4),'u1'))
  self.tex['cloudMap']=imageTex(cv2.imread('clouds.jpg',0))
  rng=np.random.default_rng(617)
  self.tex['grainMap']=imageTex(rng.integers(0,256,(512,512),'u1'))
  self.tex['volume']=ctx.texture3d((96,96,96),1,rng.integers(0,256,(96,96,96),'u1').tobytes())
  self.skies=[]
  for f in ['industrial_sunset_02','wasteland_clouds','kloofendal_38d_partly_cloudy','qwantani_sunset']:
   x=cv2.imread(f+'_puresky.hdr',-1)[:,:,::-1]
   if not quality:x=cv2.resize(x,(2048,1024),interpolation=3)
   t=imageTex(np.minimum(x,350).astype('f2'));t.repeat_y=False
   self.skies.append(t)
  self.output=ctx.framebuffer([ctx.texture((w,h),4,dtype='f1')])
 def bind(self,k,s,tex):
  p=self.program[k]
  for n,v in s.items():uni(p,n,v)
  for i,(n,v) in enumerate(tex.items()):
   if n in p:self.tex[v].use(i);p[n].value=i
 def run(self,k,b,s,tex):
  self.fb[b].use();self.bind(k,s,tex)
  self.full[k].render(vertices=3)
 def render(self,t,jitter=(0.,0.)):
  s=shots.scene(t)
  s['poster']=getattr(self,'poster',0.)
  ctx=self.ctx
  E=s['eye'];F=norm(s['target']-E);side=norm(np.cross(F,s['top']));side=R(F,s['roll']*pi/180.)@side
  U=np.cross(side,F);tanF=math.tan(s['fov']*pi/360.)
  sun=norm(s['sun']);s['sun']=sun
  proj=V([1/(self.asp*tanF),0,0,0],[0,1/tanF,0,0],[0,0,-1.000012,-.088],[0,0,-1,0])
  proj[0,2]=2.*jitter[0]/self.w
  proj[1,2]=2.*jitter[1]/self.h
  vp=proj@T(r=V(side,U,-F))@T(-E)
  dist=lut=s['radius'];L=norm(np.cross(Z,sun))
  light=T(r=V(L/dist,np.cross(sun,L)/dist,-sun/165.))@T(-s['aim'])
  r=s['rocket'];up=s['upper'];jet=r[:3,3]
  realSun=sun.copy()
  if s['space']<.5:
   realSun[2]=np.linalg.norm(sun[:2])*[.0429,.138,.785,.107][s['sky']]
  sunp=vp@np.r_[realSun,0]
  if abs(sunp[3])<1e-5:sunp[3]=.0001
  sunuv=sunp[:2]/sunp[3]*.5+.5
  s.update(res=(self.w,self.h),asp=self.asp,tim=float(t),viewProj=vp,lightMat=light,fwd=F,side=side,up=U,tanF=tanF,invRocket=np.linalg.inv(r),invUpper=np.linalg.inv(up),jetPos=jet,stagePos=up[:3,:3]@V(0,0,0)+up[:3,3],sunuv=sunuv,sunflare=(max(0.,1.36-1.5*np.linalg.norm(sunuv-.5)) if sunp[3]>0 else 0.)*s['glare'])
  self.tex['skyTex']=self.skies[s['sky']]
  objs=[]
  if s['show']:
   objs.append((1 if t<55.94 else 8,r))
   for a in angles(4,pi/4):
    objs.append((3,r@T(r=rot(a))@T((0,-5.15,66.56),R(Y,s['steer']*cos(a+t)))))
   objs.append((9 if np.linalg.norm(E-jet)<30. else 10,r))
  if s['cap']:
   objs.append((2,up))
   for i in [-1,1]:
    for idx,x,z in [(4,4.44,.72),(5,3.68,34.48)]:
     bank=s['flaps']*(1. if idx==4 else .72)+s['bank']*i
     objs.append((idx,up@T((i*x,.11,z),rot(i*bank)@np.diag([i,1.,1.]))))
  if s['pad']:
   objs.append((6,T()))
   for i in [-1,1]:objs.append((7,T((i*5.65,16.35,s['arms']),rot(i*s['openarm']))))
  ctx.enable_only(gl.DEPTH_TEST)
  for k in ['shadow','mesh']:
   fb=self.sm if k=='shadow' else self.fb['geo']
   fb.use();fb.clear(0,0,0,0,depth=1.)
   self.bind(k,s,{v:v for v in ['shadowTex','paint','grainMap','skyTex']})
   for idx,m in objs:
    p=self.program[k];uni(p,'M',m);uni(p,'obj',idx);self.objects[idx][k].render()
  if s['fleck']>.01:
   ctx.enable(gl.PROGRAM_POINT_SIZE)
   self.bind('ice',s|{'M':r if s['show'] else up},{})
   self.full['ice'].render(mode=gl.POINTS,vertices=s['count'])
  ctx.enable_only(0)
  self.run('world','world',s,dict(geoTex='geo',skyTex='skyTex',cloudMap='cloudMap',grainMap='grainMap'))
  self.run('fx','fx',s,dict(worldTex='world',volume='volume'))
  self.run('combine','main',s,dict(worldTex='world',fxTex='fx'))
  for j,src in zip('1234x',['main','b1','b2','b3','b2']):
   w,h=self.tex['a'+j].size
   self.run('blur','a'+j,dict(dx=((3. if j=='x' else 1.)/w,0.),cut=int(j=='1')),dict(src=src))
   self.run('blur','b'+j,dict(dx=(6./w,0.) if j=='x' else (0.,1./h),cut=0),dict(src='a'+j))
  self.run('finish','end',s,dict(geoTex='geo',src='main',b1='b1',b2='b2',b3='b3',b4='b4',bx='bx',txt='txt'))
 def sample(self,frame,N=4,fps=24):
  ctx=self.ctx;t=(frame+.5)/fps
  i=max(j for j,x in enumerate(shots.cuts[:-1]) if x<=t*104/60)
  lo,hi=shots.cuts[i:i+2]
  self.fb['total'].use();self.fb['total'].clear()
  if N==4:points=[(-.375,-.125),(.125,-.375),(-.125,.375),(.375,.125)]
  else:points=[(((j*.7548776662+.5)%1.)-.5,((j*.56984029+.5)%1.)-.5) for j in range(1,N+1)]
  for j,jit in enumerate(points):
   dt=((j+.5)/N-.5)*.475/fps
   tt=min(hi*60/104-1e-6,max(lo*60/104+1e-6,t+dt))
   self.render(tt,jit)
   ctx.enable_only(gl.BLEND);ctx.blend_func=(gl.ONE,gl.ONE)
   self.run('accum','total',dict(gain=1./N),dict(src='end'))
   ctx.enable_only(0)
  self.run('copy','swap',{},dict(src='total'))
  return self.fb['swap'].read(components=4,alignment=1)
 def pixels(self):
  self.run('copy','swap',{},dict(src='end'))
  return np.frombuffer(self.fb['swap'].read(components=4,alignment=1),np.uint8).reshape(self.h,self.w,4)[::-1,:,:3]
def sheet(times,name='test',w=832,h=352,cols=2,q=0):
 f=Film(w,h,q);a=[];tic=time.time()
 for t in times:
  f.render(t);x=f.pixels()[:,:,::-1].copy()
  cv2.imwrite('%s_%06.2f.jpg'%(name,t),x,[1,96])
  cv2.putText(x,'%.2f'%t,(8,24),cv2.FONT_HERSHEY_PLAIN,1.35,(255,245,100))
  a.append(x)
 print(len(a),'frames',time.time()-tic,flush=True)
 while len(a)%cols:a.append(np.zeros_like(a[0]))
 cv2.imwrite(name+'.jpg',np.vstack([np.hstack(a[i:i+cols]) for i in range(0,len(a),cols)]),[1,94])
if __name__=='__main__':sheet([float(x) for x in sys.argv[1:]])

