"""Voice timing shared by audio.py and scene.html. WARP maps video time -> storyboard time (the times used in scene.html)."""
import subprocess,numpy as np,base64,json
V='voice-mine/{:02}.flac'
DUR=[float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',V.format(i)])) for i in range(1,11)]
NEW=[0]+list(np.cumsum(DUR));OLD=[0,5.67,8.83,15.10,20.38,25.94,31.69,37.57,41.33,45.82,50.92]
K=json.load(open('voice_anchors.json'))  # from prepare_voice.py
WARP=[(0,0)]
for i in range(10): WARP+=[(float(NEW[i]+a),b) for a,b in K[i]]+[(float(NEW[i+1]),OLD[i+1])]
X,Y=zip(*WARP);to_new=lambda t:float(np.interp(t,Y,X));END=float(NEW[-1])
if __name__=='__main__':
    R=15000;v=np.concatenate([np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',V.format(i),'-ac','1','-ar',str(R),'-f','s16le','-']),'<i2')[:int(DUR[i-1]*R)] for i in range(1,11)]).astype(float)
    w=R//30;e=np.array([np.sqrt((v[j*w:(j+1)*w]**2).mean()) for j in range(len(v)//w)]);e=np.clip((e/np.percentile(e,92)-.07)/.93,0,1)
    u=lambda n:'data:image/png;base64,'+base64.b64encode(open(f'../../character/{n}.png','rb').read()).decode()
    open('timing.js','w').write(f"const WARP={json.dumps(WARP)},ENV={json.dumps([round(x,2) for x in e])},END={END},BODY='{u('body')}',ARM='{u('arm')}';")
