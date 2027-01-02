"""python3 prepare_voice.py recording.m4a  ->  voice-mine/NN.flac + voice_anchors.json (word timing for captions)"""
import sys,os,json,subprocess,wave,tempfile,numpy as np
from pocketsphinx import Decoder
# spoken phrases per line: start/end seconds in the recording
L=[[(.67,3.33),(3.98,6.22)],[(8.18,9.28),(9.93,10.91)],[(12.52,13.51),(13.87,14.98),(15.64,17.70)],[(19.55,20.19),(20.55,21.39),(22.42,24.37)],[(25.72,26.35),(26.71,27.71),(28.67,31.18)],[(33.30,33.93),(34.56,34.83),(35.35,37.40)],[(39.54,42.67),(43.60,45.03)],[(46.64,48.04),(48.39,50.33)],[(51.55,52.16),(52.59,54.14),(54.59,55.80)],[(56.89,60.27),(60.77,62.04)]]
T=["your car moves because of thousands of tiny fires and this little part lights every single one","it's called a spark plug let's look inside the engine","this is a cylinder it's like a metal can the piston inside slides up and down","step one the piston goes down and pulls in air and a little bit of fuel","step two the piston comes back up and squeezes it all into a tiny space","step three zap the spark plug makes a tiny bolt of lightning","the fuel burns gets super hot and pushes the piston down that push is what moves your car","the piston turns this crank just like your legs turn the pedals on a bike","step four the piston pushes the smoke out and it starts all again","on the highway this happens about twenty times every second that's a lot of tiny fires"]
# (index of a caption's first word, storyboard time), last = end of speech
C=[[(0,.02),(3,1.1),(5,1.75),(9,3.2),(13,4.2),5.6],[(0,5.72),(5,7.27),8.75],[(0,8.9),(4,10.6),(9,12.63),(12,13.5),15],[(0,15.14),(2,16.78),(6,18),(10,18.95),20.3],[(0,20.42),(2,22.05),(7,23.5),25.85],[(0,25.98),(2,27.6),(3,28.97),(7,29.8),31.6],[(0,31.73),(3,32.5),(6,33.9),(11,35.8),37.48],[(0,37.62),(5,39.1),(10,40.05),41.28],[(0,41.38),(2,42.65),(8,44.3),45.75],[(0,45.87),(5,47),(10,49.26),50.85]]
PRE,POST,CAP,R=.13,.25,.5,44100
w=tempfile.mktemp(suffix='.wav');subprocess.run(['ffmpeg','-v','error','-y','-i',sys.argv[1],'-af','highpass=f=75,afftdn=nr=10:nf=-52,equalizer=f=250:t=q:w=1:g=-1.5,equalizer=f=4000:t=q:w=1:g=2,acompressor=threshold=-20dB:ratio=1.5:attack=10:release=150,volume=7dB,alimiter=limit=0.8:level=false'  # fixed gain keeps the louds and quiets
 ,'-ac','1','-ar',str(R),w],check=True)
x=np.frombuffer(wave.open(w).readframes(-1),'<i2').astype(float);os.makedirs('voice-mine',exist_ok=True);K=[];n=lambda s:int(s*R)
for i,(ph,t,c) in enumerate(zip(L,T,C)):
    a=x[n(ph[0][0]-PRE):n(ph[0][1])]
    for (p,q),(r,s) in zip(ph,ph[1:]):           # keep the natural room tone, shorten pauses over CAP seconds
        h=min(r-q,CAP)/2;m=n(.02);u,v=x[n(q):n(q+h)+m].copy(),x[n(r-h)-m:n(s)].copy();k=np.linspace(0,1,2*m)
        y=np.concatenate([u,np.zeros(len(v)-2*m)]);y[-len(v):][:2*m]*=1-k;v[:2*m]*=k;y[-len(v):]+=v;a=np.concatenate([a,y])
    speech=len(a)/R;a=np.concatenate([a,x[n(ph[-1][1]):n(ph[-1][1]+POST)]]);a[:n(.03)]*=np.linspace(0,1,n(.03));a[-n(.08):]*=np.linspace(1,0,n(.08))
    subprocess.run(['ffmpeg','-v','error','-y','-f','s16le','-ar',str(R),'-ac','1','-i','-',f'voice-mine/{i+1:02}.flac'],input=a.astype('<i2').tobytes(),check=True)
    for pad in (.4,.2,.6,.1,.8,.05,1):       # the aligner sometimes drops the last words; retry with other padding
        b=subprocess.run(['ffmpeg','-v','error','-i',f'voice-mine/{i+1:02}.flac','-af',f'apad=pad_dur={pad}','-ar','16000','-f','s16le','-'],capture_output=True,check=True).stdout
        d=Decoder(samprate=16000,loglevel='FATAL',beam=1e-100,wbeam=1e-80,pbeam=1e-100);d.set_align_text(t);d.start_utt();d.process_raw(b,full_utt=True);d.end_utt()
        W=[(s.word.split('(')[0],s.start_frame/100) for s in d.seg() if s.word[0]!='<']
        if [z[0] for z in W]==t.split(): break
    else: sys.exit(f'line {i+1} does not match the script: {W}')
    K.append([(max(.05,W[j][1]),o) for j,o in c[:-1]]+[(round(speech,2),c[-1])]);print(i+1,round(len(a)/R,2),' '.join(f'{p}:{q}' for p,q in W),'END',round(speech,2))
json.dump(K,open('voice_anchors.json','w'))
