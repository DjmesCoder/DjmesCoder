"""Voice timing shared by audio.py and scene.html. WARP maps video time -> storyboard time (the times used in scene.html)."""
import subprocess,numpy as np,base64,json
DUR=[float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'voice/{i:02}.mp3'])) for i in range(1,11)]
NEW=[0]+list(np.cumsum(DUR));OLD=[0,5.67,8.83,15.10,20.38,25.94,31.69,37.57,41.33,45.82,50.92]
K=[[(2.647,2.723),(3.173,3.211),(5.337,5.307)],[(1.149,1.211),(1.619,1.6),(2.712,2.816)],[(.908,1.074),(1.235,1.768),(2.196,2.932),(3.017,3.802),(5.099,5.912)],[(.597,.706),(1.105,1.684),(3.952,4.937)],[(.629,.694),(1.136,1.673),(4.482,5.201)],[(.69,.682),(1.247,1.678),(1.68,2.235),(2.173,3.034),(4.282,5.373)],[(.882,.8),(1.282,.85),(2.086,1.867),(2.803,2.233),(4.038,3.49),(4.415,4.11),(6.167,5.512)],[(1.401,1.5),(1.8,1.55),(3.785,3.39)],[(.645,.681),(1.187,1.319),(2.644,2.86),(3.045,2.988),(4.324,4.171)],[(2.816,2.679),(3.228,3.444),(4.464,4.734)]]
WARP=[(0,0)]
for i in range(10): WARP+=[(NEW[i]+a,OLD[i]+b) for a,b in K[i]]+[(NEW[i+1],OLD[i+1])]
X,Y=zip(*WARP);to_new=lambda t:float(np.interp(t,Y,X));END=NEW[-1]
if __name__=='__main__':
    R=15000;v=np.concatenate([np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',f'voice/{i:02}.mp3','-ac','1','-ar',str(R),'-f','s16le','-']),'<i2')[:int(DUR[i-1]*R)] for i in range(1,11)]).astype(float)
    w=R//30;e=np.array([np.sqrt((v[j*w:(j+1)*w]**2).mean()) for j in range(len(v)//w)]);e=np.clip(e/np.percentile(e,92),0,1)
    u=lambda n:'data:image/png;base64,'+base64.b64encode(open(f'../../character/{n}.png','rb').read()).decode()
    open('timing.js','w').write(f"const WARP={json.dumps(WARP)},ENV={json.dumps([round(x,2) for x in e])},END={END},BODY='{u('body')}',ARM='{u('arm')}';")
