from model import *
import struct,json
data=bytearray()
doc=dict(asset=dict(version='2.0',generator='STARSHIP film model'),scene=0,scenes=[dict(nodes=[])],nodes=[],meshes=[],materials=[],buffers=[],bufferViews=[],accessors=[])
def mat(name,c,m,r):
 doc['materials'].append(dict(name=name,doubleSided=True,pbrMetallicRoughness=dict(baseColorFactor=[*c,1.],metallicFactor=m,roughnessFactor=r)))
mat('Stainless steel',[.65,.67,.69],.87,.285)
mat('Thermal tiles',[.028,.035,.039],.11,.69)
mat('Hinges',[.198,.221,.243],.69,.37)
mat('Ceramic',[.033,.034,.042],.21,.62)
mat('Copper',[.59,.26,.083],.73,.31)
mat('Bell',[.24,.21,.182],.85,.36)
def add(a):
 a=np.ascontiguousarray(a,dtype='<f4')
 assert np.isfinite(a).all()
 n=len(doc['bufferViews'])
 doc['bufferViews'].append(dict(buffer=0,byteOffset=len(data),byteLength=a.nbytes,target=34962))
 doc['accessors'].append(dict(bufferView=n,componentType=5126,count=len(a),type='VEC3',min=a.min(0).tolist(),max=a.max(0).tolist()))
 data.extend(a.tobytes())
 return n
def part(g,name,p=O,r=np.eye(3)):
 a=g.arr().reshape(-1,3,7).copy()
 c=a[:,:,6].mean(1).astype(int)
 idx=np.array([{1:0,2:1,3:2,4:0,5:3,6:4,12:5,15:0,16:3,18:3}.get(i,2) for i in c])
 idx[(c==15)&(a[:,:,1].mean(1)<.23)]=1
 r=R(X,-pi/2)@r
 a[:,:,:3]=a[:,:,:3]@r.T
 a[:,:,3:6]=a[:,:,3:6]@r.T
 cross=np.cross(a[:,1,:3]-a[:,0,:3],a[:,2,:3]-a[:,0,:3])
 good=np.linalg.norm(cross,axis=1)>1e-9
 rev=(cross*a[:,0,3:6]).sum(1)<0
 a[rev]=a[rev,::-1]
 prim=[]
 for i in sorted(set(idx)):
  group=a[good&(idx==i)].reshape(-1,7)
  if not len(group):continue
  prim.append(dict(material=int(i),attributes=dict(POSITION=add(group[:,:3]),NORMAL=add(group[:,3:6]))))
 n=len(doc['nodes'])
 doc['meshes'].append(dict(name=name,primitives=prim))
 doc['nodes'].append(dict(name=name,mesh=n,translation=(R(X,-pi/2)@p).tolist()))
 doc['scenes'][0]['nodes'].append(n)
part(booster(),'Super Heavy')
part(engines(),'Raptor x33')
for j,a in enumerate(angles(4,pi/4)):
 part(grid(),'Grid fin %d'%(j+1),rot(a)@V(0,-5.15,66.56),rot(a))
part(starship(),'Starship',Z*71.5)
for i in [-1,1]:
 for g,x,z in [(aft,4.44,.72),(fore,3.68,34.48)]:
  part(g(),g.__name__+(' L' if i<0 else ' R'),V(x*i,.11,z+71.5),rot(.098*i)@np.diag([i,1.,1.]))
doc['buffers']=[dict(byteLength=len(data))]
j=json.dumps(doc,separators=(',',':')).encode()
j+=b' '*(-len(j)%4)
path=Path('../outputs/Starship.glb')
path.write_bytes(struct.pack('<4sIII4s',b'glTF',2,28+len(j)+len(data),len(j),b'JSON')+j+struct.pack('<I4s',len(data),b'BIN\0')+data)
payload=path.read_bytes()
magic,v,size,ls,typ=struct.unpack('<4sIII4s',payload[:20])
assert size==len(payload) and json.loads(payload[20:20+ls])==doc
assert len(doc['nodes'])==11 and all(b['byteOffset']+b['byteLength']<=len(data) for b in doc['bufferViews'])
print(size,'bytes,',len(data)//72,'triangles')

