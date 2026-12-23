import cv2,numpy as np,subprocess as sp,imageio_ffmpeg as ff,sys,soundfile as sf
from pathlib import Path
from shots import cuts,scene
for mode in sys.argv[1:]:
 fn='../outputs/Starship'+('' if mode=='compact' else '-Master')+'.mp4'
 cap=cv2.VideoCapture(fn)
 print(fn,cap.get(cv2.CAP_PROP_FRAME_WIDTH),cap.get(cv2.CAP_PROP_FRAME_HEIGHT),cap.get(cv2.CAP_PROP_FRAME_COUNT),cap.get(cv2.CAP_PROP_FPS),flush=True)
 cap.release()
 cmd=[ff.get_ffmpeg_exe(),'-hide_banner','-nostats','-threads','3','-xerror','-i',fn,'-filter_threads','2','-vf','scale=160:68:flags=fast_bilinear,format=gray','-an','-fps_mode','passthrough','-f','rawvideo','-','-vn','-ac','2','-ar','48000','-f','wav','-y','decoded-'+mode+'.wav']
 with open(mode+'-decode.log','w') as log:
  raw=sp.check_output(cmd,stderr=log)
 a=np.frombuffer(raw,'u1').reshape(-1,68,160); print('decoded frames',len(a),'seconds',len(a)/24)
 dv=np.abs(np.diff(a.astype(np.int16),axis=0)).mean((1,2))
 print('Dark frames',np.where(a.mean((1,2))<1.0)[0])
 print('identical neighbors',np.where(dv==0.)[0])
 print('cuts in beats -> nearest frame luminance change',[(b,round(float(dv[round(b*24*60/104)-1]),1)) for b in [18,50,54,82,85,114,132,139,144,150,154]])
 x,sr=sf.read('decoded-'+mode+'.wav');y,_=sf.read('master.wav')
 print('decoded audio',len(x)/sr,'sec, peak',abs(x).max())
 for b in [4,50,82,114,144,150,154]:
  k=round(b*60/104*sr)
  print('waveform coherence',b,np.corrcoef(y[k:k+12000,0],x[k:k+12000,0])[0,1])
 assert len(a)==2271 and abs(len(x)/sr-len(a)/24)<.03
 print('OK',flush=True)


