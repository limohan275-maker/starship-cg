from render import *
W,H=4096,1728
frame=round(79.36*24)
if 'test' in sys.argv:W,H=1024,432
base=shots.scene
def take(t):
 s=base(t)
 m=R(Y,1.23)@rot(2.30)
 s.update(upper=T(-m[:,2]*25,m),heat=.847,flaps=.48,bank=.048,eye=V(-19,-111,38),target=V(-21,0,0),roll=14.,fov=30.,fleck=.57)
 return s
shots.scene=take
f=Film(W,H,1)
f.poster=1.
n=15 if W>2000 else 3
x=f.sample(frame,n)
image=np.frombuffer(x,'u1').reshape(H,W,4)[::-1,:,2::-1].copy()
cv2.imwrite('../outputs/Starship-Poster.jpg' if W>2000 else 'cover.jpg',image,[1,97])



