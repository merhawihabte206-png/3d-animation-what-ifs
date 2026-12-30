# python3 sfx.py events.json dur out.wav   events: [[t,"name",optional pitch or gain],...]
import sys,json,wave,numpy as np
R=44100; ev=json.load(open(sys.argv[1])); dur=float(sys.argv[2]); out=np.zeros(int(R*(dur+2))); rng=np.random.default_rng(7)
def T(d): return np.arange(int(R*d))/R
def nz(d): return rng.uniform(-1,1,int(R*d))
def lp(x,k): return np.convolve(x,np.ones(k)/k,'same')
def piano(f,d=1.3): t=T(d); return sum(np.sin(2*np.pi*f*h*t)*np.exp(-t*(2.2+h*1.1))/h**1.3 for h in range(1,7))*.35*np.minimum(1,t*300)
def make(n,a=None):
  if n=='tap': t=T(.09); return np.sin(2*np.pi*(a or 420)*t)*np.exp(-t*60)*.7+nz(.09)*np.exp(-t*120)*.25
  if n=='step': t=T(.12); return np.sin(2*np.pi*95*t)*np.exp(-t*38)*.7+lp(nz(.12),12)*np.exp(-t*45)*.8
  if n=='thud': t=T(.4); return np.sin(2*np.pi*(80-70*t)*t)*np.exp(-t*10)+lp(nz(.4),30)*np.exp(-t*16)
  if n=='whoosh': t=T(.35); return lp(nz(.35),9)*np.sin(np.pi*t/.35)**2*1.3
  if n=='swish': t=T(.45); return lp(nz(.45),5)*np.sin(np.pi*t/.45)**2*.6
  if n=='clank': t=T(.6); return sum(np.sin(2*np.pi*f*t)*np.exp(-t*d) for f,d in[(1130,9),(1760,11),(2470,14),(3320,18)])*.24
  if n=='ding': t=T(1.1); return (np.sin(2*np.pi*1318*t)+.5*np.sin(2*np.pi*1976*t))*np.exp(-t*4)*.4
  if n=='pop': t=T(.12); return np.sin(2*np.pi*(300+3500*t)*t)*np.exp(-t*30)*.7
  if n=='boing': t=T(.5); return np.sin(2*np.pi*(180*t+9*np.sin(2*np.pi*9*t)*np.exp(-t*5)))*np.exp(-t*6)*.6
  if n=='cheer': t=T(2.2); return lp(nz(2.2),4)*np.minimum(1,t*4)*np.exp(-np.maximum(0,t-1)*2)*(1+.35*np.sin(2*np.pi*7*t))*.45+sum(np.sin(2*np.pi*(f+30*np.sin(2*np.pi*5*t+f))*t)*.02 for f in(640,720,850))
  if n=='gasp': t=T(.4); return lp(nz(.4),6)*(t/.4)**2*.6
  if n=='piano': return piano(a or 440)
  raise SystemExit('unknown sound '+n)
for e in ev:
  x=make(e[1],e[2] if len(e)>2 else None); i=int(R*e[0]); x=x[:max(0,len(out)-i)]; out[i:i+len(x)]+=x
out=np.tanh(out*.9)*.32; out=out[:int(R*dur)]
w=wave.open(sys.argv[3],'wb'); w.setparams((1,2,R,0,'NONE','')); w.writeframes((out*32767).astype('<i2').tobytes()); w.close()
