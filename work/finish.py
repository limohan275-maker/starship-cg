import subprocess as sp,imageio_ffmpeg as ff
from pathlib import Path
import sys
binary=ff.get_ffmpeg_exe()
def run(a):sp.run([binary,'-y','-hide_banner','-loglevel','warning']+a,check=True)
out=Path('../outputs');out.mkdir(exist_ok=True)
master=str(out/'Starship-Master.mp4')
mobile=str(out/'Starship.mp4')
tags=['-metadata','title=星舰  /  STARSHIP','-metadata','comment=Independent CG concept film. Sound effects edition | CC BY 4.0 | Contains modified EUMETSAT data','-movflags','+faststart']
if 'main' in sys.argv:
 Path('reels.txt').write_text(''.join("file 'reel%02d.mp4'\n"%i for i in range(8)))
 run(['-f','concat','-safe','0','-i','reels.txt','-i','master.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','320k','-af','volume=-0.82dB','-ar','48000']+tags+[master])
if 'small' in sys.argv:
 run(['-i',master,'-vf','scale=1920:810:flags=lanczos','-threads','5','-c:v','libx264','-preset','fast','-crf','18','-maxrate','18M','-bufsize','36M','-c:a','copy']+tags+[mobile])
