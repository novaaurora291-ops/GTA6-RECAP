# original procedural synthwave-ish bed, 96 bpm, Am-F-C-G, writes music.wav (48k stereo)
import numpy as np, wave, sys
sr = 48000; dur = float(sys.argv[1]) if len(sys.argv)>1 else 420
bpm = 96; beat = 60/bpm; bar = beat*4
n = int(sr*dur); t = np.arange(n)/sr
out = np.zeros((n,2), np.float32)
def note(f): return 440*2**((f-69)/12)
chords = [[57,60,64],[53,57,60],[48,52,55],[55,59,62]]  # Am F C G
roots = [45,41,36,43]
rng = np.random.default_rng(7)
def env(L, a=0.01, r=0.2):
    e = np.ones(L); A=int(a*sr); R=int(r*sr)
    e[:A]=np.linspace(0,1,A); e[-R:]*=np.linspace(1,0,R); return e
nb = int(dur/bar)+1
for b in range(nb):
    c = chords[b%4]; t0 = b*bar; i0=int(t0*sr); L=int(bar*sr)
    if i0>=n: break
    L=min(L,n-i0); tt=np.arange(L)/sr
    # pad: detuned saws softened (sum of few harmonics)
    pad=np.zeros(L)
    for m in c:
        for det in (-0.08,0.08):
            f=note(m+12)*(1+det/100)
            for h in range(1,6): pad+=np.sin(2*np.pi*f*h*tt+h)/h**1.6
    pad*=env(L,0.6,0.8)*0.035
    lfo=0.5+0.5*np.sin(2*np.pi*0.25*(tt+t0))
    out[i0:i0+L,0]+=pad*(0.8+0.2*lfo); out[i0:i0+L,1]+=pad*(1-0.2*lfo)
    # bass: 8th-note pulse
    for k in range(8):
        j0=i0+int(k*beat/2*sr); Lb=int(beat/2*sr*0.9)
        if j0+Lb>n: break
        tb=np.arange(Lb)/sr; f=note(roots[b%4])
        s=(np.sin(2*np.pi*f*tb)+0.3*np.sin(2*np.pi*2*f*tb))*np.exp(-tb*6)*0.16
        out[j0:j0+Lb]+=s[:,None]
    # drums (from bar 2): kick on beats, snare on 2/4, hats on 8ths
    if b>=2:
        for k in range(4):
            j0=i0+int(k*beat*sr); Lk=int(0.25*sr)
            if j0+Lk>n: break
            tk=np.arange(Lk)/sr
            kick=np.sin(2*np.pi*(50+90*np.exp(-tk*30))*tk)*np.exp(-tk*9)*0.28
            out[j0:j0+Lk]+=kick[:,None]
            if k in (1,3):
                sn=rng.standard_normal(Lk)*np.exp(-tk*18)*0.06
                out[j0:j0+Lk,0]+=sn; out[j0:j0+Lk,1]+=sn
        for k in range(8):
            j0=i0+int((k+0.0)*beat/2*sr); Lh=int(0.05*sr)
            if j0+Lh>n: break
            hh=np.diff(rng.standard_normal(Lh+1))*np.exp(-np.arange(Lh)/sr*60)*0.018
            out[j0:j0+Lh,0]+=hh*0.7; out[j0:j0+Lh,1]+=hh
# fade in/out
fi=int(2*sr); fo=int(4*sr)
out[:fi]*=np.linspace(0,1,fi)[:,None]; out[-fo:]*=np.linspace(1,0,fo)[:,None]
out/=np.max(np.abs(out))*1.12
w=wave.open('music.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr)
w.writeframes((out*32767).astype(np.int16).tobytes()); w.close(); print('music ok', dur)
