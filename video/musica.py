import numpy as np,wave
sr=44100;D=52.5;n=int(sr*D);t=np.arange(n)/sr
def note(m):return 440*2**((m-69)/12)
chords=[[57,60,64,69],[53,57,60,65],[48,52,55,64],[55,59,62,67]]
pad=np.zeros(n)
seg=6.5625
for i in range(8):
    c=chords[i%4];a=int(i*seg*sr);b=min(n,int((i+1)*seg*sr)+int(.8*sr))
    tt=np.arange(b-a)/sr;env=np.minimum(1,tt/1.2)*np.minimum(1,(b-a)/sr-tt)/1
    env=np.clip(env,0,1)
    for m in c:
        f=note(m)
        for d in (-.15,.15):
            pad[a:b]+=env*np.sin(2*np.pi*(f*(1+d/100))*tt+np.sin(2*np.pi*.2*tt))*.05
    bass=note(c[0]-12);pad[a:b]+=env*np.sin(2*np.pi*bass*tt)*.08
# pulse 100bpm from 4.4s to 46.4
beat=60/100;kick=np.zeros(n)
for k in np.arange(4.4,46.4,beat):
    a=int(k*sr);L=int(.25*sr);tt=np.arange(L)/sr
    kick[a:a+L]+=np.sin(2*np.pi*(50+70*np.exp(-tt*30))*tt)*np.exp(-tt*14)*.35
    h=int((k+beat/2)*sr);HL=int(.05*sr)
    if h+HL<n: kick[h:h+HL]+=np.random.randn(HL)*np.exp(-np.arange(HL)/sr*90)*.03
# whooshes
wh=np.zeros(n)
for w in [4.4,8.6,14.4,20.2,26.6,31.6,36.6,41.8,46.4]:
    a=int((w-.6)*sr);L=int(.9*sr);x=np.random.randn(L);x=np.convolve(x,np.ones(30)/30,'same')
    e=np.sin(np.linspace(0,np.pi,L))**2;wh[a:a+L]+=x*e*.12
# shimmer at intro and outro
sh=np.zeros(n)
for s0 in (0.2,46.6):
    a=int(s0*sr);L=int(3*sr);tt=np.arange(L)/sr
    for m in (81,88,93):sh[a:a+L]+=np.sin(2*np.pi*note(m)*tt)*np.exp(-tt*1.3)*.04
mix=pad+kick+wh+sh
fade=np.ones(n);fo=int(2.5*sr);fade[-fo:]=np.linspace(1,0,fo);fade[:int(.3*sr)]=np.linspace(0,1,int(.3*sr))
mix*=fade;mix/=np.max(np.abs(mix))*1.15
st=np.stack([mix,mix],1)
w=wave.open('/tmp/aud/music.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(sr);w.writeframes((st*32767).astype(np.int16).tobytes());w.close()
