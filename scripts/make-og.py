# Builds the three 1200x630 share images (assets/og-home.jpg, og-game.jpg, og-content.jpg) in the site's single-accent look.
import pathlib
from PIL import Image,ImageDraw,ImageFont
root=pathlib.Path(__file__).resolve().parent.parent;A=root/'assets';ACC=(63,208,255)
F=lambda s,serif=True:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/'+('DejaVuSerif-Bold.ttf' if serif else 'DejaVuSans.ttf'),s)
def grad(c1,c2):
    im=Image.new('RGB',(1200,630));px=im.load()
    for y in range(630):
        t=y/629;c=tuple(int(c1[i]+(c2[i]-c1[i])*t) for i in range(3))
        for x in range(1200):px[x,y]=c
    return im
face=Image.open(A/'face.webp').convert('RGBA');logo=Image.open(A/'logo.webp').convert('RGBA')
fit=lambda im,h:im.resize((int(im.width*h/im.height),h),Image.LANCZOS)
h=grad((24,36,74),(12,17,34));rt=grad((16,40,110),(12,17,34));h.paste(rt.crop((600,0,1200,630)),(600,0))
fh=fit(face,400);h.paste(fh,(300-fh.width//2,110),fh);lg=fit(logo,400);h.paste(lg,(900-lg.width//2,110),lg);d=ImageDraw.Draw(h)
d.text((300,580),'Game Dev',font=F(50),fill='white',anchor='mm');d.text((900,580),'Content',font=F(50),fill='white',anchor='mm');d.text((600,52),'Krasmi',font=F(54),fill='white',anchor='mm');d.text((600,98),'Game producer, A/V and content creator',font=F(26,False),fill=(200,210,230),anchor='mm')
h.save(A/'og-home.jpg','JPEG',quality=84,optimize=True,progressive=True)
g=grad((24,36,74),(12,17,34));fg=fit(face,560);g.paste(fg,(1200-fg.width-80,70),fg);d=ImageDraw.Draw(g)
d.rectangle((70,200,170,208),fill=ACC);d.text((70,230),'Game Dev',font=F(96),fill='white');d.text((70,350),'Production, design and teamwork',font=F(32,False),fill=(215,222,238));d.text((70,392),'behind the builds',font=F(32,False),fill=(215,222,238));d.text((70,540),'Krasmi, Micke Krasila',font=F(30),fill=ACC)
g.save(A/'og-game.jpg','JPEG',quality=84,optimize=True,progressive=True)
c=grad((16,40,110),(12,17,34));lc=fit(logo,520);c.paste(lc,(1200-lc.width-90,55),lc);d=ImageDraw.Draw(c)
d.rectangle((70,200,170,208),fill=ACC);d.text((70,230),'Content',font=F(96),fill='white');d.text((70,350),'Production with Draconic Precision',font=F(32,False),fill=(215,222,238));d.text((70,540),'Krasmi, Wyrmscale Syndicate',font=F(30),fill=ACC)
c.save(A/'og-content.jpg','JPEG',quality=84,optimize=True,progressive=True);print('og done')
