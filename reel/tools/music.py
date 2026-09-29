"""Original background bed for the Mirren reel: I-V-vi-IV in C, 104 BPM.
Synthesised from scratch (sines, noise, envelopes), so there is no third-party
recording or sample in it and no licence to track."""
import numpy as np, soundfile as sf, sys
SR=48000; BPM=104; beat=60/BPM; DUR=float(sys.argv[2]) if len(sys.argv)>2 else 48.0
N=int(DUR*SR); L=np.zeros(N); R=np.zeros(N)
rng=np.random.default_rng(7)
def note(f): return 440*2**((f-69)/12)
def add(sig,t0,pan=0.0,gain=1.0):
    i=int(t0*SR); j=min(N,i+len(sig))
    if i>=N: return
    s=sig[:j-i]*gain
    L[i:j]+=s*np.sqrt(0.5*(1-pan)); R[i:j]+=s*np.sqrt(0.5*(1+pan))
def env(n,a,d):  # attack then exponential decay
    t=np.arange(n)/SR; e=np.minimum(1,t/a)*np.exp(-t/d); return e
def tone(f,dur,a=0.005,d=0.4,harm=(1,0.35,0.12)):
    n=int(dur*SR); t=np.arange(n)/SR
    s=sum(h*np.sin(2*np.pi*f*(k+1)*t) for k,h in enumerate(harm))
    return s*env(n,a,d)
def lp(x,a=0.15):  # one-pole low-pass
    y=np.empty_like(x); acc=0.0
    for i,v in enumerate(x): acc+=a*(v-acc); y[i]=acc
    return y
kick_n=int(0.35*SR); tk=np.arange(kick_n)/SR
kick=np.sin(2*np.pi*(45+90*np.exp(-tk*28))*tk)*np.exp(-tk*9)
clap=lp(rng.standard_normal(int(0.18*SR)),0.5)*env(int(0.18*SR),0.001,0.05)
hat=np.diff(rng.standard_normal(int(0.05*SR)+1))*env(int(0.05*SR),0.0005,0.012)
prog=[(60,[60,64,67]),(55,[55,59,62]),(57,[57,60,64]),(53,[53,57,60])]  # C G Am F
bar=4*beat; t=0.0; b=0
while t<DUR:
    root,ch=prog[b%4]
    for k in range(4):
        tb=t+k*beat
        if k in (0,2): add(kick,tb,0,0.9)
        if k in (1,3): add(clap,tb,0.1,0.35)
        for h in (0,0.5): add(hat,tb+h*beat,-0.3,0.18 if h else 0.1)
        add(tone(note(root-24),beat*0.9,0.01,0.35,(1,0.2)),tb,0,0.5)
    for n in ch:  # soft pad
        add(tone(note(n),bar,0.25,1.6,(1,0.25,0.08)),t,(n%3-1)*0.3,0.08)
    arp=ch+[ch[1]+12]
    for k in range(8):  # pluck arpeggio on eighths
        add(tone(note(arp[k%4]+12),beat*0.6,0.002,0.18,(1,0.5,0.2)),t+k*beat/2,0.35 if k%2 else -0.35,0.12)
    t+=bar; b+=1
mix=np.stack([L,R],1)
fade=int(1.2*SR); mix[:int(0.3*SR)]*=np.linspace(0,1,int(0.3*SR))[:,None]; mix[-fade:]*=np.linspace(1,0,fade)[:,None]
mix/=np.max(np.abs(mix))*1.12
sf.write(sys.argv[1],mix.astype(np.float32),SR)
