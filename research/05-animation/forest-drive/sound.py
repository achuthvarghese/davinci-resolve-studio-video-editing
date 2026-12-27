"""All sound is made with maths: engine, tyres, wind, leaves, birds and a slow warm chord bed."""
import numpy as np, sys
from scipy.signal import butter, sosfilt, fftconvolve
from scipy.io import wavfile
SR = 48000; L = np.array([96, 92, 84, 140])/24; E = np.r_[0, np.cumsum(L)]; TOT = E[-1]; n = int(TOT*SR); t = np.arange(n)/SR; r = np.random.default_rng(5)
def bp(x, lo, hi, o=2): return sosfilt(butter(o, [lo, hi], 'band', fs=SR, output='sos'), x, axis=0)
def lp(x, f, o=2): return sosfilt(butter(o, f, 'low', fs=SR, output='sos'), x, axis=0)
def pan(x, p): a = (np.asarray(p)+1)*np.pi/4; return np.stack([x*np.cos(a), x*np.sin(a)], 1)
def gate(i, fi=.04, fo=.10): return np.clip((t-E[i]+fi/2)/fi, 0, 1)*np.clip((E[i+1]+fo/2-t)/fo, 0, 1)
ns = lambda: r.normal(0, 1, n)
wind = np.stack([bp(ns(), 150, 900), bp(ns(), 150, 900)], 1)*(.6+.4*np.sin(t*.7+1))[:, None]*.05+np.stack([bp(ns(), 2500, 7000), bp(ns(), 2500, 7000)], 1)*(.5+.5*np.sin(t*.9))[:, None]**2*.016
# engine: firing pulses with wobble; volume, tone and side change per shot
rpm = 1900+120*np.sin(t*.8)+40*np.sin(t*3.1); ph = np.cumsum(rpm/60*2/SR)*2*np.pi; eng = sum(np.sin(ph*k+k*k*.7)*a for k, a in ((.5, .35), (1, 1), (1.5, .3), (2, .55), (3, .3), (4, .2), (6, .1)))*(1+.18*lp(ns(), 30)*8); eng = np.tanh(eng*.7)
tyre = bp(ns(), 350, 2600)
y1 = 28.5+11.5*t; dist = np.hypot(y1-38, 3.4); v1 = np.minimum(1, (4.2/dist)**1.25); p1 = np.clip(-.65*np.exp(-((y1-40)/9)**2), -1, 1)   # shot 1 passes by
dop = np.interp(t, [0, .7, 1.1, 4], [1.05, 1.05, .95, .95]); ph1 = np.cumsum(rpm*dop/60*2/SR)*2*np.pi; e1 = np.tanh(.7*sum(np.sin(ph1*k+k*k*.7)*a for k, a in ((.5, .35), (1, 1), (2, .55), (3, .3), (4, .2))))
u4 = np.clip((t-E[3])/L[3], 0, 1); v4 = 1/(1+9*u4**1.6)
car = pan((lp(e1, 900)*.20+tyre*.22)*v1*gate(0), p1)+pan((lp(eng, 700)*.13+tyre*.09)*gate(1), .0)+pan((lp(eng, 1100)*.15+tyre*.08)*gate(2), .2)+pan((lp(eng, 600)*.15+tyre*.08)*v4*gate(3, .04, .01), 0)
for tr in (E[1]+66/24,):   # soft whoosh as the near trunk crosses the picture
    car += pan(bp(ns(), 200, 1500)*np.exp(-((t-tr)/.07)**2)*.13, np.clip((tr-t)*5, -1, 1))
birds = np.zeros((n, 2))
for k in range(17):
    s = r.uniform(.1, TOT-1); f0 = r.uniform(2600, 4600); amp = r.uniform(.006, .017); pp = r.uniform(-.9, .9)
    for j in range(r.integers(2, 6)):
        d = r.uniform(.05, .11); i0 = int((s+j*.15)*SR); m = int(d*SR); 
        if i0+m >= n: break
        x = np.arange(m)/m; f = f0*(1+.22*np.sin(x*np.pi*r.uniform(.8, 1.8))); birds[i0:i0+m] += pan(np.sin(2*np.pi*np.cumsum(f)/SR)*np.sin(np.pi*x)**2*amp, pp)
# music: D major colours, one chord per shot, opening up on the rise
ch = [[38, 57, 62, 66, 69], [35, 54, 62, 66, 69], [43, 55, 59, 66, 71], [38, 57, 62, 66, 69, 73, 78]]; mus = np.zeros((n, 2)); hz = lambda m: 440*2**((m-69)/12)
for i, c in enumerate(ch):
    a = np.clip((t-E[i]+.5)/1.3, 0, 1); b = np.clip((E[i+1]+.9-t)/1.4, 0, 1) if i < 3 else 1; env = (a*a*(3-2*a))*b
    for j, m in enumerate(c):
        for det, pp in ((-.12, -.6), (.12, .6)): f = hz(m+det); x = sum(np.sin(2*np.pi*f*k*t+j+k)*(.55**(k-1))/k for k in (1, 2, 3, 4)); mus += pan(x*env*(.022 if m < 45 else .0135)*(1+.25*np.sin(t*.5+j)), pp*(j > 0))
for i, c in enumerate(ch):   # soft plucked notes
    nt = [x+12 for x in c[2:]]
    for k in range(int(L[i]/.4375)):
        s = E[i]+k*.4375; i0 = int(s*SR); m = min(n-i0, int(2.2*SR)); x = np.arange(m)/SR; f = hz(nt[(k*2+i) % len(nt)]); mus[i0:i0+m] += pan((np.sin(2*np.pi*f*x)+.3*np.sin(4*np.pi*f*x)*np.exp(-x*4))*np.exp(-x*2.6)*np.clip(x/.008, 0, 1)*.022, .5*np.sin(k*1.7))
ir = np.exp(-np.arange(int(2.6*SR))/SR*2.4)[:, None]*r.normal(0, 1, (int(2.6*SR), 2)); ir = lp(ir, 4200); ir /= np.sqrt((ir**2).sum(0)); wet = np.stack([fftconvolve(mus[:, k]+birds[:, k]*.8, ir[:, k])[:n] for k in (0, 1)], 1); mus = mus+wet*.45
mix = wind+car+birds+mus*1.25; mix *= (np.clip(t/.5, 0, 1)*np.clip((TOT-t)/1.3, 0, 1))[:, None]; mix = sosfilt(butter(2, 32, 'high', fs=SR, output='sos'), mix, axis=0); mix /= np.abs(mix).max()*1.12
for nm, x in (('car', car), ('music', mus), ('wind', wind)): print(nm, [round(20*np.log10(np.sqrt((x[(t >= E[i]) & (t < E[i+1])]**2).mean())+1e-9), 1) for i in range(4)])
wavfile.write(sys.argv[1], SR, (mix*32767).astype('i2'))
