# 公開前チェック: 12コマ一覧 + フレーム差分スパイク。python3 sheet.py reel.mp4 out.jpg
import sys,subprocess,numpy as np
from PIL import Image
v,o=sys.argv[1],sys.argv[2]
d=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',v]))
ts=[0.05,0.5,1.0,1.6,2.2,3.5,5.0,6.5,8.0,9.5,10.8,d-0.2]
S=Image.new('RGB',(6*270,2*480),'white')
for i,t in enumerate(ts):
    raw=subprocess.check_output(['ffmpeg','-v','error','-ss',str(t),'-i',v,'-frames:v','1','-vf','scale=270:480','-f','rawvideo','-pix_fmt','rgb24','-'])
    S.paste(Image.fromarray(np.frombuffer(raw,np.uint8).reshape(480,270,3)),((i%6)*270,(i//6)*480))
S.save(o,quality=85)
raw=subprocess.check_output(['ffmpeg','-v','error','-i',v,'-vf','scale=108:192,format=gray','-f','rawvideo','-'])
F=np.frombuffer(raw,np.uint8).reshape(-1,192,108).astype(np.float32)
df=np.abs(np.diff(F,axis=0)).mean(axis=(1,2));med=np.median(df)
print('dur %.2f'%d,'spikes:',[('%.2f'%((i+1)/30),round(float(x),1)) for i,x in enumerate(df) if x>max(6,med*6)])
