import re,subprocess,os
s=open('film.py').read().split('SHOTS=[')[1].split('\n')[0]; L=re.findall(r"\('(\w+)',([\d.]+),\w+\)",s); os.makedirs('sc',exist_ok=True)
for n,d in L:
    k=len(os.listdir(f'frames/{n}')); assert k==round(float(d)*12),(n,k)
with open('list.txt','w') as f:
    for n,d in L:
        for i in range(round(float(d)*12)): f.write(f"file 'frames/{n}/{i:04d}.jpg'\nduration {1/12:.6f}\n")
subprocess.check_call(['ffmpeg','-v','error','-y','-r','12','-f','concat','-safe','0','-i','list.txt','-i','mix.wav','-vf',"setpts=N/12/TB,tpad=stop_duration=1.2:color=black,eq=gamma=1.16:saturation=1.05,scale=1080:1920:flags=lanczos,unsharp=5:5:0.5,fade=t=in:d=0.5,fade=t=out:st=54.95:d=0.3,ass=subs.ass,fps=24",
 '-c:v','libx264','-crf','24','-maxrate','4M','-bufsize','8M','-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart','Room_9.mp4'])
