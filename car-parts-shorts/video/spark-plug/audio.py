"""Soft sound effects and a light marimba bed -> sfx.wav; also captions.srt"""
import numpy as np,wave,re
from timing import to_new,END
R=44100;D=END;n=int(R*D);o=np.zeros(n);rng=np.random.default_rng(2)
def add(t,x,g,m=True): i=int((to_new(t) if m else t)*R);x=x[:max(0,n-i)];o[i:i+len(x)]+=x*g
T=lambda d:np.arange(int(d*R))/R
def note(f,d=.7): t=T(d);return (np.sin(2*np.pi*f*t)+.3*np.sin(8*np.pi*f*t)*np.exp(-t*25))*np.exp(-t*7)*np.minimum(1,t/.004)
def popp(): t=T(.12);return np.sin(2*np.pi*(380*t+2600*t*t))*np.exp(-t*28)
def noise(d,lo,hi):
    m=int(d*R);X=np.fft.rfft(rng.standard_normal(m));f=np.fft.rfftfreq(m,1/R);X[(f<lo)|(f>hi)]=0;x=np.fft.irfft(X,m);return x/abs(x).max()
ev=lambda d,a,r:np.minimum(1,T(d)/a)*np.minimum(1,(d-T(d))/r)
C=[[261.6,329.6,392,523.3],[220,261.6,329.6,440],[174.6,220,261.6,349.2],[196,246.9,293.7,392]]
b=.3;k=0;pat=[0,2,1,3,2,1,3,2]
while k*b<D-.8: add(k*b,note(C[(k//8)%4][pat[k%8]]),.045,False);k+=1
for t in(3.25,5.75,9.4,12.7,15.15,18,20.43,26,33.95,38.2,41.4,43,47):add(t,popp(),.2)
for t in(7.5,35.6,39,45.7):add(t,noise(.5,400,3000)*ev(.5,.25,.25),.1)
add(16.9,noise(3,500,2500)*ev(3,.8,.8),.06)
add(22.1,(lambda t:np.sin(2*np.pi*(180*t+35*t*t)))(T(3))*ev(3,.3,.3),.035)
for t in(4.2,27.62,29.3):add(t,noise(.35,1800,7000)*np.exp(-T(.35)*11)*(.6+.4*np.sign(np.sin(2*np.pi*55*T(.35)))),.2)
add(31.8,noise(1.8,80,700)*ev(1.8,.5,.9),.16)
t=T(.7);add(34.1,np.sin(2*np.pi*(55*t+8*(1-np.exp(-t*12))))*np.exp(-t*6),.35)
add(42.7,noise(1.6,300,1600)*ev(1.6,.2,.8),.1)
for a,d in((0,3.3),(35.75,1.82),(45.82,5.1)):add(a,noise(d,50,180)*ev(d,.3,.3)*(1+.5*np.sin(2*np.pi*11*T(d))),.07)
# subscribe gag (real seconds)
H=END-1.72;add(END-2.85,popp(),.24,False);add(H-.2,noise(.2,500,4000)*ev(.2,.15,.05),.1,False)
t=T(.25);add(H,np.sin(2*np.pi*(90*t+9*(1-np.exp(-t*30))))*np.exp(-t*16),.4,False);add(H,noise(.06,1500,6000)*np.exp(-T(.06)*60),.14,False)
for d0,f0 in((.12,1568),(.26,2093)):
    t=T(.9);add(H+d0,(np.sin(2*np.pi*f0*t)+.35*np.sin(2*np.pi*f0*2.76*t)*np.exp(-t*9))*np.exp(-t*6),.07,False)
with wave.open('sfx.wav','wb') as w:w.setnchannels(1);w.setsampwidth(2);w.setframerate(R);w.writeframes((np.clip(o,-1,1)*32767).astype('<i2').tobytes())
src=open('scene.html').read();src=src[src.index('const C=[['):src.index('function caption')]
f=lambda t:f"00:00:{int(t):02},{round(t%1*1000):03}"
L=re.findall(r"""\[([\d.]+),([\d.]+),(?:'([^']*)'|"([^"]*)")\]""",src)
open('captions.srt','w').write("\n".join(f"{i}\n{f(to_new(float(a)))} --> {f(to_new(float(b)))}\n{(x or y).replace('*','')}\n" for i,(a,b,x,y) in enumerate(L,1)));print(len(L),abs(o).max())
