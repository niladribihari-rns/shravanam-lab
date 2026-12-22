#!/usr/bin/env python3
"""Build static language-specific pages and OG cards. Optional --all generates all lesson/language/theme variants."""
import argparse, json, html, pathlib, shutil, subprocess, math
from functools import lru_cache
from PIL import Image, ImageDraw, ImageFont, features
P=pathlib.Path(__file__).resolve().parent
BASE='https://niladribihari-rns.github.io/shravanam-lab/'
LANG={'en':'english','or':'odia','hi':'hindi'}
BRAND={'en':'Shravanam Lab','or':'ଶ୍ରବଣମ୍ ଲ୍ୟାବ୍','hi':'श्रवणम् लैब'}
SCRIPT={'en':'Bhagavad Gita 1.1','or':'ଭଗବଦ୍‌ଗୀତା ୧.୧','hi':'भगवद्गीता १.१'}
LABEL={'en':'Summary · Questions · Life practice','or':'ସାରାଂଶ, ପ୍ରଶ୍ନୋତ୍ତର, ଜୀବନରେ ପ୍ରୟୋଗ','hi':'सारांश, प्रश्नोत्तर, जीवन में प्रयोग'}
LN={'en':'English','or':'ଓଡ଼ିଆ','hi':'हिन्दी'}
FONT={'en':'DejaVu Sans','or':'Noto Sans Oriya','hi':'Noto Sans Devanagari'}
assert features.check('raqm')
@lru_cache(maxsize=150)
def font(lang,size,bold=True):
    path=subprocess.check_output(['fc-match','-f','%{file}',FONT[lang]+':style='+('Bold' if bold else 'Regular')],text=True).strip()
    return ImageFont.truetype(path,size,layout_engine=ImageFont.Layout.RAQM)
def rgb(h):return tuple(int(h[i:i+2],16) for i in (1,3,5))
def mix(a,b,t):return '#'+''.join('%02x'%round(x*(1-t)+y*t) for x,y in zip(rgb(a),rgb(b)))
def lum(h):
    v=[x/255 for x in rgb(h)]
    return sum(w*(x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4) for w,x in zip((.2126,.7152,.0722),v))
def theme(p):
    if p['id']==41:return '#c91d50','#f23667','#fce8ef','#ebcdd7'
    a=p['start']
    while 1.05/(lum(a)+.05)<4.6:a=mix(a,'#000000',.08)
    return a,p['start'],mix(p['end'],'#FFFFFF',.24),mix(p['start'],'#FFFFFF',.55)
def center(draw, xy, text, f, ink):
    b=draw.textbbox((0,0),text,font=f);draw.text((xy[0]-(b[0]+b[2])/2,xy[1]-(b[1]+b[3])/2),text,font=f,fill=ink)
def card(l,k,p,out):
    a,bright,light,border=theme(p)
    small=Image.new('RGB',(300,158))
    small.putdata([rgb(mix(light,'#ffffff',.65*x/299+.35*y/157)) for y in range(158) for x in range(300)])
    im=small.resize((1200,630),Image.Resampling.BILINEAR);d=ImageDraw.Draw(im)
    d.rounded_rectangle((38,38,1162,592),radius=30,fill='white',outline=border,width=3)
    d.rounded_rectangle((38,38,55,592),radius=8,fill=bright)
    d.rounded_rectangle((900,75,1125,555),radius=30,fill=light)
    # Original geometric lotus symbol: no copied source artwork.
    cx,cy=1012,275
    d.ellipse((930,193,1094,357),outline=border,fill='white',width=3)
    for angle in [0,45,90,135]:
        petal=Image.new('RGBA',(170,170));pd=ImageDraw.Draw(petal);pd.ellipse((60,9,110,161),outline=a,width=6)
        petal=petal.rotate(angle,resample=Image.Resampling.BICUBIC);im.paste(petal,(cx-85,cy-85),petal)
    d=ImageDraw.Draw(im);d.ellipse((995,258,1029,292),fill=a)
    d.text((85,72),BRAND[k],font=font(k,37),fill=a)
    d.text((85,135),('Śrīla Prabhupāda Nectar' if l.get('collection')=='prabhupada-nectar' else 'KathaSindhu')+' · Mission PIE 108',font=font('en',24,False),fill='#524650')
    d.line((85,182,856,182),fill=border,width=3)
    d.text((85,205),({'en':'19 Feb 1966 · New York','or':'୧୯ ଫେବୃଆରୀ ୧୯୬୬, ନ୍ୟୁୟର୍କ','hi':'१९ फ़रवरी १९६६, न्यूयॉर्क'}[k] if l.get('collection')=='prabhupada-nectar' else SCRIPT[k]),font=font(k,28),fill=a)
    for sz in range(60,26,-2):
        f=font(k,sz);lines=[];line=''
        for word in l['title'][k].split():
            n=(line+' '+word).strip()
            if line and d.textlength(n,font=f)>760:lines.append(line);line=word
            else:line=n
        if line:lines.append(line)
        if len(lines)<=3 and max(d.textlength(v,font=f) for v in lines)<=760 and len(lines)*(sz+19)<=222:break
    y=263
    for line in lines:
        b=d.textbbox((0,0),line,font=f);d.text((85,y-b[1]),line,font=f,fill='#211d29');y+=sz+19
    d.text((85,520),LABEL[k],font=font(k,23,False),fill=a)
    d.rounded_rectangle((919,431,1106,495),radius=24,fill=a)
    center(d,(1012,463),LN[k],font(k,27),'white')
    assert y<=505
    im.save(out,optimize=True)
def document(title,desc,url,img,lang='en',lesson='',tid=41):
    e=lambda x:html.escape(x,quote=True)
    met=''
    for key,val in {'og:type':'website','og:site_name':'Shravanam Lab','og:title':title,'og:description':desc,'og:url':url,'og:image':img,'og:image:secure_url':img,'og:image:type':'image/png','og:image:width':'1200','og:image:height':'630','og:image:alt':title}.items():met+=f'<meta property="{key}" content="{e(val)}">\n'
    for key,val in {'twitter:card':'summary_large_image','twitter:title':title,'twitter:description':desc,'twitter:image':img,'twitter:image:alt':title}.items():met+=f'<meta name="{key}" content="{e(val)}">\n'
    return f'''<!DOCTYPE html><html lang="{lang}"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{e(title)}</title><meta name="description" content="{e(desc)}"><link rel="canonical" href="{e(url)}">{met}<link rel="stylesheet" href="styles.css"><script defer src="app.js"></script></head><body data-theme="{tid}" data-lesson="{e(lesson)}"><header class="top"><a class="brand" href="index.html">{e(BRAND[lang])}</a><nav id="languages" class="lang" aria-label="Language"></nav><div class="tools"><select id="theme" aria-label="Theme"></select><button id="dark">Dark / light</button><button id="large">Large text</button></div></header><main aria-live="polite"><div class="hero"><h1>{e(title)}</h1><p>{e(desc)}</p></div><noscript><p>Please enable JavaScript for the interactive lesson.</p></noscript></main></body></html>'''
def main():
    ap=argparse.ArgumentParser();ap.add_argument('--all',action='store_true');ap.add_argument('--output',type=pathlib.Path,default=P);arg=ap.parse_args();out=arg.output.resolve();out.mkdir(parents=True,exist_ok=True)
    lessons=json.loads((P/'lessons.json').read_text());palettes=json.loads((P/'palettes.json').read_text())['palettes'];assert {p['id'] for p in palettes}==set(range(1,109))
    if out!=P:
        for file in ('styles.css','app.js','lessons.json','palettes.json','awards.js','awards.css','qr-local.js','QR-LICENSE.txt','completion.html'):shutil.copy2(P/file,out/file)
    for l in lessons:
        for k,localized in LANG.items():
            for p in palettes if arg.all else [x for x in palettes if x['id']==41]:
                suffix='' if p['id']==41 else f"-theme-{p['id']}"
                stem=l['slug']+'-'+localized+suffix+'.html';im='og-'+l['id']+'-'+localized+suffix+'.png'
                card(l,k,p,out/im);(out/stem).write_text(document(l['title'][k]+' · '+BRAND[k],l['subtitle'][k],BASE+stem,BASE+im,k,l['id'],p['id']),encoding='utf-8')
    (out/'index.html').write_text(document('Shravanam Lab · Listening Library','Spiritual hearing · Listen, reflect, practise and apply in English, Odia and Hindi.',BASE,BASE+'og-ks-3240-english.png'),encoding='utf-8')
    (out/'theme-manifest.json').write_text(json.dumps({'all':arg.all}))
    (out/'.nojekyll').touch()
    print('Generated', len(lessons)*3*(108 if arg.all else 1),'lesson pages and cards')
if __name__=='__main__': main()
