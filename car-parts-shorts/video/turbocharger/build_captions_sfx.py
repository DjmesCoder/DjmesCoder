"""Builds captions.ass, captions.srt and sfx.wav for the turbocharger Short."""
import numpy as np, wave
SEG=[(0,3.015,"This wheel can spin|*200,000* times|a minute,"),(3.546,4.856,"and it runs|on *garbage.*"),
(5.43,6.92,"The garbage is|your *exhaust.*"),(7.46,10.25,"Every time|a cylinder fires,|*hot gas* blasts out."),
(11.006,12.307,"Most cars|*throw it away.*"),(12.86,14.65,"A turbo aims it|at this *turbine.*"),
(15.16,17.55,"One *steel shaft*|connects it|to a second wheel,"),(17.94,19.48,"in a completely|*separate* chamber."),
(19.99,21.73,"That shaft|*barely* touches metal."),(22.18,24.07,"It *floats on oil*|thinner than a hair."),
(24.59,27.28,"The cold wheel|sucks in *fresh air*|and crams it together."),(27.77,29.24,"But squeezing air|*heats it up.*"),
(29.84,31.48,"So it runs|through an *intercooler,*"),(31.70,32.37,"which *cools it*"),(32.52,34.31,"and packs in|even more *oxygen.*"),
(35.04,36.65,"More oxygen|*burns more fuel.*"),(37.44,38.285,"Same engine,"),(38.55,39.24,"*bigger punch.*"),
(40.05,41.74,"Too much pressure|could *wreck*|the engine,"),(42.02,45.44,"so a *tiny gate* opens|and lets exhaust|skip the turbine."),
(46.01,48.06,"And that bigger punch|makes *more exhaust,*"),(48.36,50.12,"which spins the wheel|that runs on *garbage.*")]
def f(t,s): 
    c=round(t*100); return f"{c//360000}:{c//6000%60:02}:{c//100%60:02}.{c%100:02}" if s else f"00:{c//6000:02}:{c//100%60:02},{c%100:02}0"
ev=[];sr=[]
for i,(a,b,txt) in enumerate(SEG):
    ch=txt.split("|");w=[len(c.replace("200,000","two hundred thousand")) for c in ch];t=a
    for j,(c,x) in enumerate(zip(ch,w)):
        e=t+(b-a)*x/sum(w)
        hold=e if j<len(ch)-1 else min(b+.3,SEG[i+1][0] if i+1<len(SEG) else 50.47)
        p=c.split("*");k="".join("{\\c&H1A8CFF&}"+s+"{\\c&HFFFFFF&}" if n%2 else s for n,s in enumerate(p))
        ev.append(f"Dialogue: 0,{f(t,1)},{f(hold,1)},C,{{\\fscx88\\fscy88\\t(0,90,\\fscx100\\fscy100)}}{k}")
        sr.append(f"{len(sr)+1}\n{f(t,0)} --> {f(hold,0)}\n{c.replace('*','')}\n");t=e
open("captions.ass","w").write("""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 0
[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, OutlineColour, BackColour, Bold, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: C,Inter Display,108,&H00FFFFFF,&H00000000,&H80000000,-1,1,7,3,2,70,70,560,1
[Events]
Format: Layer, Start, End, Style, Text
"""+"\n".join(ev)+"\n")
open("captions.srt","w").write("\n".join(sr))
# ---- sound effects
R=44100;D=50.47;n=int(R*D);o=np.zeros(n);rng=np.random.default_rng(1)
def add(t,x,g): 
    i=int(t*R);x=x[:max(0,n-i)];o[i:i+len(x)]+=x*g
def noise(d,lo,hi):
    m=int(d*R);X=np.fft.rfft(rng.standard_normal(m));fr=np.fft.rfftfreq(m,1/R);X[(fr<lo)|(fr>hi)]=0
    x=np.fft.irfft(X,m);return x/np.abs(x).max()
def env(d,a,r): 
    t=np.arange(int(d*R))/R;return np.minimum(1,t/a)*np.minimum(1,(d-t)/r)
def whine(d,f0,f1,tau):
    t=np.arange(int(d*R))/R;fr=f1-(f1-f0)*np.exp(-t/tau);p=2*np.pi*np.cumsum(fr)/R
    return (np.sin(p)+.4*np.sin(2*p)+.2*np.sin(3.01*p))*env(d,.3,.35)
def boom(d=1.1):
    t=np.arange(int(d*R))/R;return np.sin(2*np.pi*(42*t+9*(1-np.exp(-t*14))))*np.exp(-t*4.5)*np.minimum(1,t/.004)
add(0,noise(D,35,140)*env(D,.5,.3),.07)                       # low engine rumble bed
add(0,whine(5.33,500,1600,.9),.03);add(24.49,whine(5.25,700,1900,.8),.022);add(45.91,whine(4.56,500,1700,.9),.03)
for c in (5.33,7.36,10.9,12.76,13.86,15.06,17.46,19.89,24.49,27.69,29.74,34.94,39.95,41.9,45.91): add(c-.18,noise(.42,500,5000)*env(.42,.18,.22),.11)
for b in (0,7.46,12.76,38.55): add(b,boom(),.28)
add(34.94,boom(1.4),.42);add(34.94,noise(1.6,60,900)*np.exp(-np.arange(int(1.6*R))/R*2.5),.22)
add(5.33,noise(5.5,80,500)*env(5.5,.3,.4),.07)               # exhaust
add(24.49,noise(5.2,1500,7000)*env(5.2,1,.4),.035)           # intake air
add(29.74,noise(5.2,900,4000)*env(5.2,.6,.5),.035)           # cool air
add(42.6,noise(2.8,1200,8000)*env(2.8,.05,1.8),.07)          # wastegate hiss
o=np.clip(o,-1,1)
with wave.open("sfx.wav","wb") as w: w.setnchannels(1);w.setsampwidth(2);w.setframerate(R);w.writeframes((o*32767).astype("<i2").tobytes())
print(len(ev),"captions; sfx peak",abs(o).max())
