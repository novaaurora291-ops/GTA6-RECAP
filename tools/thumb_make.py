from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageFilter
W,H=1280,720
im=Image.open('f4.jpg').crop((0,0,1600,900)).resize((W,H),Image.LANCZOS)
im=ImageEnhance.Color(im).enhance(1.35); im=ImageEnhance.Contrast(im).enhance(1.15); im=ImageEnhance.Sharpness(im).enhance(1.3)
# left gradient
g=Image.new('L',(W,H),0); d=ImageDraw.Draw(g)
for x in range(W):
    a=int(max(0,min(1,(720-x)/520))*215); d.line([(x,0),(x,H)],fill=a)
dark=Image.new('RGB',(W,H),(5,8,20)); im=Image.composite(dark,im,g)
d=ImageDraw.Draw(im)
F=lambda s:ImageFont.truetype('Anton.ttf',s)
def txt(xy,s,f,fill,stroke=8):
    d.text(xy,s,font=f,fill=fill,stroke_width=stroke,stroke_fill=(0,0,0))
YEL=(255,214,0); WHT=(255,255,255)
# badge
d.rounded_rectangle((46,40,214,112),radius=14,fill=(230,30,40))
d.text((130,76),'GTA 6',font=F(54),fill=WHT,anchor='mm')
txt((44,118),'10 CRAZY',F(150),WHT)
txt((44,290),'SECRETS',F(170),YEL)
d.rounded_rectangle((48,520,560,600),radius=14,fill=(0,0,0))
d.text((66,524),'#1 STARTS WITH A UFO',font=F(58),fill=YEL)
import math
x0,y0,x1,y1=1210,150,1075,375
ang=math.atan2(y1-y0,x1-x0); L=60
p=[(x1+L*math.cos(ang),y1+L*math.sin(ang)),(x1+L*0.8*math.cos(ang+2.2),y1+L*0.8*math.sin(ang+2.2)),(x1+L*0.8*math.cos(ang-2.2),y1+L*0.8*math.sin(ang-2.2))]
d.line([(x0,y0),(x1,y1)],fill=(0,0,0),width=36); d.polygon([(x+ (4 if i else 0),y) for i,(x,y) in enumerate(p)],fill=(0,0,0))
d.line([(x0,y0),(x1,y1)],fill=(230,30,40),width=22); d.polygon(p,fill=(230,30,40))
im.save('GTA6_Recap_Thumbnail.jpg',quality=95); im.save('GTA6_Recap_Thumbnail.png')
