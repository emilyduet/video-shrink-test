import subprocess as sp,time,os,json,re
C={'x264 crf23':'-c:v libx264 -crf 23','x264 crf28':'-c:v libx264 -crf 28','x264 crf35':'-c:v libx264 -crf 35','x265 crf28':'-c:v libx265 -crf 28 -tag:v hvc1','av1 crf35':'-c:v libsvtav1 -preset 6 -crf 35','av1 crf50':'-c:v libsvtav1 -preset 6 -crf 50','x264 720p crf23':'-vf scale=-2:720 -c:v libx264 -crf 23'}
R=[]
for s in ('film','game'):
    src=f'src/{s}.mp4'; w,h,fr=sp.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=width,height,r_frame_rate','-of','csv=p=0',src],text=True).strip().split(',')[:3]
    for n,a in C.items():
        o='out/'+s+'_'+n.replace(' ','_')+'.mp4'; t=time.time()
        sp.run(['ffmpeg','-y','-v','error','-i',src,*a.split(),'-threads','12','-pix_fmt','yuv420p','-c:a','copy','-movflags','+faststart',o],check=True,creationflags=0x4000); t=time.time()-t
        v=sp.run(['ffmpeg','-hide_banner','-i',o,'-i',src,'-lavfi',f'[0:v]fps={fr},setpts=PTS-STARTPTS,scale={w}:{h}:flags=bicubic,format=yuv420p[a];[1:v]fps={fr},setpts=PTS-STARTPTS,format=yuv420p[b];[a][b]libvmaf=n_threads=12:n_subsample=3','-f','null','-'],capture_output=True,text=True,encoding='utf8',errors='replace',creationflags=0x4000).stderr
        r=dict(src=s,mode=n,mb=round(os.path.getsize(o)/1e6,1),src_mb=round(os.path.getsize(src)/1e6,1),sec=round(t,1),vmaf=float(re.search(r'VMAF score: ([\d.]+)',v)[1])); R.append(r); print(r,flush=True)
        json.dump(R,open('results/result.json','w',encoding='utf8'),indent=1)
