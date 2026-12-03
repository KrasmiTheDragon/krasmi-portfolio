# Builds the favicon set from assets/logo.webp: favicon.ico (root), assets/favicon-32.png, apple-touch-icon.png, icon-192.png, icon-512.png and site.webmanifest.
import json,pathlib
from PIL import Image,ImageDraw
root=pathlib.Path(__file__).resolve().parent.parent
BG=(12,17,34,255)
logo=Image.open(root/'assets'/'logo.webp').convert('RGBA');logo=logo.crop(logo.getchannel('A').getbbox())
def icon(size,rounded=True):
    im=Image.new('RGBA',(size,size),(0,0,0,0));d=ImageDraw.Draw(im)
    d.rounded_rectangle((0,0,size-1,size-1),radius=int(size*.22) if rounded else 0,fill=BG)
    s=int(size*.82);l=logo.copy();l.thumbnail((s,s),Image.LANCZOS);im.alpha_composite(l,((size-l.width)//2,(size-l.height)//2));return im
base=icon(512)
base.resize((48,48),Image.LANCZOS).save(root/'favicon.ico',sizes=[(16,16),(32,32),(48,48)],format='ICO') if False else icon(256).save(root/'favicon.ico',format='ICO',sizes=[(16,16),(32,32),(48,48)])
icon(128).resize((32,32),Image.LANCZOS).save(root/'assets'/'favicon-32.png',optimize=True)
icon(180,False).convert('RGB').save(root/'assets'/'apple-touch-icon.png',optimize=True)
icon(192).save(root/'assets'/'icon-192.png',optimize=True);base.save(root/'assets'/'icon-512.png',optimize=True)
(root/'site.webmanifest').write_text(json.dumps({"name":"Krasmi | Wyrmscale Syndicate","short_name":"Krasmi","start_url":"/","display":"browser","background_color":"#0c1122","theme_color":"#0c1122","icons":[{"src":"/assets/icon-192.png","sizes":"192x192","type":"image/png"},{"src":"/assets/icon-512.png","sizes":"512x512","type":"image/png"}]},indent=1))
print('icons done')
