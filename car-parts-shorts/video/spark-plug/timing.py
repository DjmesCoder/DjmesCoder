"""Voice timing shared by audio.py and scene.html. WARP maps video time -> storyboard time (the times used in scene.html)."""
import subprocess,numpy as np,base64,json
V='voice-mine/{:02}.flac'
DUR=[float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',V.format(i)])) for i in range(1,11)]
NEW=[0]+list(np.cumsum(DUR));OLD=[0,5.67,8.83,15.10,20.38,25.94,31.69,37.57,41.33,45.82,50.92]
# (seconds into the recorded line, storyboard time) for the first word of each caption, then the end of speech
K=[[(.13,.02),(.83,1.1),(1.27,1.75),(2.93,3.2),(3.79,4.2),(4.95,5.6)],[(.12,5.72),(1.57,7.27),(2.7,8.75)],[(.12,8.9),(1.33,10.6),(2.9,12.63),(4.05,13.5),(5.08,15)],[(.1,15.14),(.95,16.78),(1.92,18),(2.96,18.95),(3.88,20.3)],[(.12,20.42),(.81,22.05),(2.27,23.5),(4.28,25.85)],[(.12,25.98),(.72,27.6),(1.45,28.97),(2.41,29.8),(3.58,31.6)],[(.12,31.73),(1.04,32.5),(1.92,33.9),(3.62,35.8),(5.25,37.48)],[(.13,37.62),(1.45,39.1),(2.52,40.05),(3.4,41.28)],[(.11,41.38),(.77,42.65),(2.34,44.3),(3.25,45.75)],[(.12,45.87),(1.26,47),(3.06,49.26),(4.27,50.85)]]
WARP=[(0,0)]
for i in range(10): WARP+=[(float(NEW[i]+a),b) for a,b in K[i]]+[(float(NEW[i+1]),OLD[i+1])]
X,Y=zip(*WARP);to_new=lambda t:float(np.interp(t,Y,X));END=float(NEW[-1])
if __name__=='__main__':
    R=15000;v=np.concatenate([np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',V.format(i),'-ac','1','-ar',str(R),'-f','s16le','-']),'<i2')[:int(DUR[i-1]*R)] for i in range(1,11)]).astype(float)
    w=R//30;e=np.array([np.sqrt((v[j*w:(j+1)*w]**2).mean()) for j in range(len(v)//w)]);e=np.clip((e/np.percentile(e,92)-.07)/.93,0,1)
    u=lambda n:'data:image/png;base64,'+base64.b64encode(open(f'../../character/{n}.png','rb').read()).decode()
    open('timing.js','w').write(f"const WARP={json.dumps(WARP)},ENV={json.dumps([round(x,2) for x in e])},END={END},BODY='{u('body')}',ARM='{u('arm')}';")
