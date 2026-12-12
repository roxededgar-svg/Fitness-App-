# usage: python3 music.py out.wav duration step1,step2,...  (minor, spannend)
import wave, struct, math, sys
out, dur, steps = sys.argv[1], float(sys.argv[2]), [float(x) for x in sys.argv[3].split(',')]
sr=44100; n=int(sr*dur)
chords=[[110,130.81,164.81],[87.31,110,130.81],[98,123.47,146.83],[82.41,103.83,123.47]]
buf=[0.0]*n
for i in range(n):
    t=i/sr; c=chords[int(t/4)%4]
    v=sum(math.sin(2*math.pi*f*t)*0.06 for f in c)*(0.7+0.3*math.sin(2*math.pi*0.25*t))
    buf[i]=v*min(1,t/1.5)*min(1,(dur-t)/1.5)
for k in range(int(dur*2)):
    t0=k*0.5
    if t0<3 or t0>dur-2: continue
    s=int(t0*sr)
    for j in range(int(0.2*sr)):
        tt=j/sr; f=100*math.exp(-tt*18)+42
        if s+j<n: buf[s+j]+=0.2*math.sin(2*math.pi*f*tt)*math.exp(-tt*15)
    if k%2==1:  # tick
        for j in range(int(0.03*sr)):
            if s+j<n: buf[s+j]+=0.05*math.sin(2*math.pi*3000*j/sr)*math.exp(-j/sr*120)
for idx,t0 in enumerate(steps):
    s=int(t0*sr); f=[440,523.25,587.33,659.25,783.99,880,1046.5][idx%7]
    for j in range(int(0.9*sr)):
        tt=j/sr
        if s+j<n: buf[s+j]+=0.15*(math.sin(2*math.pi*f*tt)+0.4*math.sin(4*math.pi*f*tt))*math.exp(-tt*5)
m=max(abs(x) for x in buf)
w=wave.open(out,'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
w.writeframes(b''.join(struct.pack('<h',int(x/m*0.85*32767)) for x in buf)); w.close()
