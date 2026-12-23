from PIL import Image,ImageDraw,ImageFont
import numpy as np
W,H=4096,1728
im=Image.new('RGBA',(W,H))
d=ImageDraw.Draw(im)
def letters(t,y,f,size,spacing,color=(221,229,230),stretch=1):
 font=ImageFont.truetype('C:/Windows/Fonts/'+f,size)
 widths=[font.getlength(ch) for ch in t]
 w=int(sum(widths)+spacing*(len(t)-1)+64)
 a=Image.new('RGBA',(w,2*size))
 x=32
 for ch,b in zip(t,widths):
  ImageDraw.Draw(a).text((x,0),ch,fill=color,font=font,anchor='lt')
  x+=b+spacing
 a=a.crop(a.getbbox());a=a.resize((int(a.width*stretch),a.height),Image.Resampling.LANCZOS)
 im.alpha_composite(a,((W-a.width)//2,y-a.height//2))
letters('星舰',432,'msyhl.ttc',77,70,(236,198,149))
letters('STARSHIP',719,'arial.ttf',247,76,(227,235,240),1.23)
letters('SOUND EFFECTS EDITION',1230,'arialbd.ttf',38,13,(180,195,207))
letters('Contains modified EUMETSAT data',1314,'arial.ttf',35,8,(178,187,197))
im.save('titles.png')
