# Kingdom Plaza wordmark: crown emblem whose three points are directory "you are here" dots
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib.removeOverlaps import removeOverlaps
import cairosvg, os
W='/workspace/kingdomplaza-work/fonts/'
OUT='/workspace/kingdomplaza-gen/src/brand/'
def inst(path,loc):
    f=TTFont(path)
    if 'fvar' in f: f=instancer.instantiateVariableFont(f,loc)
    try: removeOverlaps(f)
    except Exception as e: print('ro',e)
    return f
brico=inst(W+'brico.ttf',{'wght':800,'wdth':75,'opsz':48})
mono=TTFont(W+'dmmono.ttf')
def text_path(font,txt,x,y,size,track=0):
    gs=font.getGlyphSet();cmap=font.getBestCmap();upm=font['head'].unitsPerEm;s=size/upm
    pen=SVGPathPen(gs);cx=x
    for ch in txt:
        g=cmap[ord(ch)];tp=TransformPen(pen,(s,0,0,-s,cx,y));gs[g].draw(tp);cx+=gs[g].width*s+track
    return pen.getCommands(),cx-track-x
NAVY='#14213d';GOLD='#f2b632';MAG='#d63c7c';SKY='#5cc8e6';CREAM='#fff8ec'
def crown(ink,x=0,y=0,s=1):
    # base band + three rounded points; tips carry dots
    return f'''<g transform="translate({x} {y}) scale({s})">
<path d="M10 92 L4 30 Q4 24 10 27 L34 52 L52 12 Q56 4 60 12 L78 52 L102 27 Q108 24 108 30 L102 92 Z" fill="{ink}"/>
<rect x="10" y="98" width="92" height="12" rx="3" fill="{ink}"/>
<circle cx="56" cy="8" r="8" fill="{SKY}"/><circle cx="8" cy="22" r="7" fill="{GOLD}"/><circle cx="104" cy="22" r="7" fill="{MAG}"/>
<path d="M56 50 l5.2 10.6 11.7 1.7 -8.5 8.2 2 11.6 -10.4-5.5 -10.4 5.5 2-11.6 -8.5-8.2 11.7-1.7z" fill="{GOLD}"/>
</g>'''
def lockup(ink,sub,fn):
    k,kw=text_path(brico,'KINGDOM',140,74,88)
    p,pw=text_path(mono,'PLAZA',144,112,30,track=16)
    w=int(140+max(kw,pw)+8)
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} 124" width="{w}" height="124" role="img" aria-label="Kingdom Plaza">{crown(ink,4,4,1)}<path d="{k}" fill="{ink}"/><path d="{p}" fill="{sub}"/></svg>'
    open(OUT+fn,'w').write(svg);return w
w=lockup(NAVY,'#b5317a','logo.svg');lockup(CREAM,GOLD,'logo-light.svg')
em=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-4 -4 120 120" width="120" height="120">{crown(NAVY)}</svg>'
open(OUT+'emblem.svg','w').write(em)
emL=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-4 -4 120 120" width="120" height="120">{crown(CREAM)}</svg>'
open(OUT+'emblem-light.svg','w').write(emL)
fav=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 128 128"><rect width="128" height="128" rx="28" fill="{NAVY}"/>{crown(CREAM,12,10,0.94)}</svg>'
open(OUT+'favicon.svg','w').write(fav)
for s in (16,32,180,512):
    cairosvg.svg2png(bytestring=fav.encode(),write_to=OUT+f'icon-{s}.png',output_width=s,output_height=s)
from PIL import Image
Image.open(OUT+'icon-512.png').save(OUT+'favicon.ico',sizes=[(16,16),(32,32),(48,48)])
# preview
prev=f'<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="520"><rect width="1200" height="260" fill="{CREAM}"/><rect y="260" width="1200" height="260" fill="{NAVY}"/><image href="file://{OUT}logo.svg" x="60" y="60" width="{w*1.1}" height="136"/><image href="file://{OUT}logo-light.svg" x="60" y="320" width="{w*1.1}" height="136"/><image href="file://{OUT}favicon.svg" x="900" y="60" width="128" height="128"/><image href="file://{OUT}icon-32.png" x="1060" y="60" width="32" height="32"/></svg>'
cairosvg.svg2png(bytestring=prev.encode(),write_to='/workspace/kingdomplaza-work/logo_prev1.png',unsafe=True)
print('ok',w)
