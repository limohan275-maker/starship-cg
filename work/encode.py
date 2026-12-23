from render import *
import subprocess as sp,imageio_ffmpeg as ff
W,H=3072,1296
fps=24
blocks=[0,18,50,82,114,132,144,154,164]
def encode(f,i):
 start,stop=map(lambda x:round(x*fps*60/104),blocks[i:i+2])
 dest='reel%02d.mp4'%i
 args=[ff.get_ffmpeg_exe(),'-y','-loglevel','warning','-f','rawvideo','-pixel_format','rgba','-video_size',f'{W}x{H}','-framerate',str(fps),'-i','-','-vf','vflip,scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-crf','15','-preset','fast','-threads','4','-g','48','-keyint_min','12','-an',dest]
 p=sp.Popen(args,stdin=sp.PIPE,bufsize=W*H*8)
 tic=time.time()
 for j in range(start,stop):
  t=(j+.5)/fps
  n=7 if 65.77<t<88.85 else 6 if 10.38<t<18.5 or 26.5<t<34.6 or 47.3<t<54.1 or 84.2<t<89.42 else 5
  x=f.sample(j,n,fps)
  p.stdin.write(x)
  if (j-start)%24==0:
   a=np.frombuffer(x,'u1').reshape(H,W,4)[::-1,:,2::-1].copy()
   cv2.imwrite('frames/f%04d.jpg'%j,cv2.resize(a,(800,338),interpolation=cv2.INTER_AREA),[1,96])
   print('reel',i,'frames',j-start+1,'of',stop-start,'time',round(t,3),'elapsed',round(time.time()-tic,2),flush=True)
 p.stdin.close()
 if p.wait()!=0:raise RuntimeError(dest)
 print('done',i,round(time.time()-tic,2),flush=True)
if __name__=='__main__':
 Path('frames').mkdir(exist_ok=True)
 f=Film(W,H,1)
 for a in sys.argv[1:]:encode(f,int(a))



