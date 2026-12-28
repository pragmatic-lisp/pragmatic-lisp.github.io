# The logo beside its name, with the letters as outlines so no font is needed to
# show it. Writes wordmark.svg and wordmark-on-light.svg beside this file.
#
#   python3 assets/logo/wordmark.py PATH/TO/Inter-SemiBold.otf
#
# Needs fonttools, and Inter from https://rsms.me/inter
import os, re, sys
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
here=os.path.dirname(os.path.abspath(__file__))
f=TTFont(sys.argv[1]); gs,cm,hm=f.getGlyphSet(),f.getBestCmap(),f['hmtx']
k=430/f['head'].unitsPerEm; x=1130; pen=SVGPathPen(gs,lambda v:'%.1f'%v)
for ch in 'pragmatic lisp':
    n=cm[ord(ch)]; gs[n].draw(TransformPen(pen,(k,0,0,-k,x,632))); x+=hm[n][0]*k-430*.03
for src,name,ink in(('logo','wordmark','#F4F1EA'),('logo-on-light','wordmark-on-light','#1B1F26')):
    s=open(os.path.join(here,src+'.svg')).read()
    s=s.replace('viewBox="0 0 1024 1024"','viewBox="0 0 %d 1024"'%round(x+40))
    s=s.replace('</svg>','  <path fill="%s" d="%s"/>\n</svg>'%(ink,pen.getCommands()))
    open(os.path.join(here,name+'.svg'),'w').write(s)
