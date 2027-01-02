"""original.webp -> character.png (face filled white), body.png + arm.png (animation layers)"""
from PIL import Image,ImageDraw
import numpy as np
from scipy import ndimage as nd
a=np.array(Image.open('character/original.webp').convert('RGBA')).astype(float)
# channel colours: blue overalls -> red, greys -> near black (shading kept)
R,G,B=a[...,0].copy(),a[...,1].copy(),a[...,2].copy(); m=np.clip((B-R)/80,0,1)   # 0 = not blue, 1 = full overalls blue
v=B/165
for i,c in enumerate((228,30,34)): a[...,i]=a[...,i]*(1-m)+np.clip(c*v,0,255)*m
grey=(abs(R-G)<14)&(abs(G-B)<14)&(R>35)&(R<110)
a[grey,:3]*=.62
l,_=nd.label(a[...,3]<128); head=nd.binary_dilation(l==l[300,500],iterations=5)
al=a[...,3:]/255; w=a.copy(); w[...,:3]=a[...,:3]*al+255*(1-al); w[...,3]=255; a[head]=w[head]
Image.fromarray(a.astype('uint8')).save('character/character.png')
H,W=a.shape[:2]; Y,X=np.mgrid[:H,:W]; EX,EY=772,672
op=a[...,3]>20; cut=op&~((X-EX)**2+(Y-EY)**2<20**2); l,_=nd.label(cut)
arm=(l==l[520,850])
for i in np.unique(l[225:350,890:1000]):
    if i: arm|=(l==i)
joint=(X-EX)**2+(Y-EY)**2<20**2
b=a.copy(); b[nd.binary_dilation(arm,iterations=5)&~joint]=0; c=a.copy(); c[~(arm|(joint&op))]=0
im=Image.fromarray(b.astype('uint8')); d=ImageDraw.Draw(im)   # clear eyes and mouth; drawn live
d.rectangle((636,572,694,612),fill=im.getpixel((610,590)))  # old name tag, the 9GG logo goes here
d.rectangle((558,332,708,428),fill='white'); d.rectangle((603,238,640,326),fill='white'); d.rectangle((692,228,730,316),fill='white')
im.save('character/body.png'); Image.fromarray(c.astype('uint8')).save('character/arm.png')
