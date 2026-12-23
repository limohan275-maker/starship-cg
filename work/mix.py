# All sources are existing recordings. Effects-only public edition.

import numpy as np,soundfile as sf,scipy.signal as sig
sr=48000
secs=round(164*60/104*24)/24
N=round(secs*sr)
sfx=np.zeros((N,2))
def get(p):
 a,s=sf.read(p,always_2d=True)
 assert s==sr and a.shape[1]==2
 return a
ocean=get('ocean.wav')
blast=get('ignition.wav')
steel=get('clamp.wav')
def put(a,t,gain,start=0,end=None,rate=1,fade=.055,tail=.28,pan=0,reverse=False,low=0):
 x=a[round(start*sr):round(end*sr) if end else None].copy()
 if reverse:x=x[::-1]
 if rate!=1:x=sig.resample_poly(x,100,round(rate*100),axis=0)
 if low:x=sig.sosfilt(sig.butter(3,low,fs=sr,output='sos'),x,axis=0)
 m=round(t*sr); x=x[:N-m]
 u=np.arange(len(x))/sr
 level=np.minimum(np.clip(u/fade,0,1),np.clip((u[-1]-u)/tail,0,1))
 sfx[m:m+len(x)]+=x*level[:,None]*gain*np.array([1-pan,1+pan])
put(ocean,0,.66,fade=.44,tail=3.3)
put(steel,2.305-.63,.37,0,2.4,pan=-.37)
put(steel,4.615-1.08/.76,.32,0,2.4,.76,pan=.29)
put(steel,8.077-.79/.73,.45,4.,6.8,.73)
put(ocean,10.05,1.13,1,11,rate=.81,fade=1.28,tail=2.6)
put(steel,19.61-.63/.61,.51,0,2.8,.61,pan=-.15)
put(steel,24.81-.79,.59,4.,6.8,pan=.24)
put(blast,27.335,.408,tail=2.7)
put(blast,30.6,.212,2.1,9.8,.7,fade=1.9,tail=3.2,low=670)
put(ocean,36.77,1.05,2.,10.,rate=1.12,fade=1.07,tail=2.)
put(blast,47.31-1.51/1.24,.236,0,6.87,1.24,low=3300)
put(steel,47.31-.63/.74,.28,0,2.8,.74)
put(blast,58.88-1.51/.84,.29,0,7.1,.84,low=1120,tail=1.1)
put(steel,64.62-.78/.71,.66,4.,6.8,.71,pan=-.07,tail=1.)
put(blast,72.9,.174,1.56,10.9,1.03,reverse=True,low=1590,tail=1.25)
put(ocean,74.37,1.33,0,10,rate=1.06,fade=1.4,tail=2.3)
put(blast,83.38-1.51/1.11,.277,0,7.,1.11,low=3180,tail=1.16)
put(ocean,84.57,2.02,2.33,12,rate=.97,fade=1.2,tail=2.58)
put(ocean,85.73,1.33,3.36,10.,rate=1.31,fade=.72,tail=2.35,pan=-.29)
sf.write('effects.wav',sfx,sr,subtype='PCM_24')
master=sfx.copy()*1.72
over=np.maximum(0.,np.abs(master)-.804)
master=np.sign(master)*(np.minimum(.804,np.abs(master))+.14*np.tanh(over/.14))
print('peak, rms, duration',np.abs(master).max(),master.std(),len(master)/sr)
sf.write('master.wav',master,sr,subtype='PCM_24')


