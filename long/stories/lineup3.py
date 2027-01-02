import sys
from lineup2 import *
from lift import *
def c(t,d,y=0,h=.5): return view(V(*t),d,y,h)
def w0(m): g(m)
def d0(m,t): [actor(m,t,w,(-8+1.8*i,0,0),0,hands=((-.5,1.6,.4),(.5,1.6,.4))) for i,w in enumerate((YOU,SAM,GRAN,RAY,FIRE,OTIS,BETTY,NICK,GENT[1],GUY[1]))]
def w1(m): cabin(m,O)
def d1(m,t): liftpanel(m,t,O,"SAM"); hatch(m,t,O,.9); you(m,t,(-1.5,0,-.3),.15,expr="surprised",turn=.3); actor(m,t,SAM,(.9,0,-.3),-.1,wear=("sauce",)); cat(m,t,(-3.5,0,-1.6),.3,s=.6); basketrope(m,(-.3,2.6,.3),HATCH)
def w2(m): booth(m,O)
def d2(m,t): tv(m,t,O,dict(expr="surprised"),dict(turn=-.4),lit="SA"); actor(m,t,GRAN,(-1.9,0,-1),0,seat=1.1,hands=((-.5,1.9,.9),(.5,2.2,.9))); actor(m,t,RAY,(1.9,0,-1),0,seat=1.1,expr="squint"); mic(m,(-1.9,1.35,.5)); notebook(m,(-.2,1.5,.5),tilt(-1.2),.45,2); fiver(m,(1.7,1.4,.6),tilt(-1.5),.9); dumplingbox(m,(2.7,1.35,.4),.8,open=True); cat(m,t,(-6.3,2.9,-3.),.3,"loaf",s=.8)
def w3(m): lobby(m,O)
def d3(m,t): liftdoors(m,t,O,1,"1"); you(m,t,LY,0,expr="surprised"); actor(m,t,SAM,LS,0); party(m,t,O,-.5); actor(m,t,GRAN,(-2.6,0,-1),.8); actor(m,t,RAY,(3.2,0,-.5),-.8); trumpet(m,(0,2.3,1),rot(.9))
def w4(m): pass
def d4(m,t): shakybridge(m,t,O); actor(m,t,SCIENTIST,V(1,sway(1,t),0),-1.2); actor(m,t,GUY[0],V(-1,sway(-1,t),0),1.2,expr="surprised")
def d5(m,t): expo(m,t,O,1,True); actor(m,t,OTIS,otis_spot(O,1),0,hands=((-1.3,2.6,.2),(1.3,2.6,.2))); [actor(m,t,GENT[i%4],(-5.4+1.8*i,0,3+.5*(i%2)),pi) for i in range(7)]
def d6(m,t): fallcab(m,t,O); you(m,t,(-1.2,.9,0),0,expr="surprised"); actor(m,t,SAM,(1.2,.7,0),0)
def d7(m,t): tower(m,t,O,.6)
def d8(m,t): notebook(m,(-2,2,0),eye3,1.,4); notebook(m,(2.2,2,0),eye3,1.,6,peel=.99); bigbtn(m,(-4.6,2,0),"S"); bigbtn(m,(4.9,2.6,0),"K",0); fiver(m,(4.9,1.2,0)); qcard(m,(-4.6,3.6,0),"?"); paw(m,(4.9,2.6,.3),(7,4,.5))
def w9(m): roof(m,O)
def d9(m,t): actor(m,t,GRAN,(-1.6,0,.2),.6,hands=(None,(.9,2,.9))); basketrope(m,(0,.6,.6),(0,4,.6))
def w10(m): safebridge(m,O)
def d10(m,t): actor(m,t,SCIENTIST,(1,.5,0),-1.2); actor(m,t,GUY[2],(-1,.5,0),1.2)
S={"cast":(w0,d0,c((.1,1.7,0),16.5)),"cab":(w1,d1,c((.3,2.9,-1),9.6)),"panel":(w1,d1,c((3,3.3,-2),5.4,-8)),"booth":(w2,d2,c((0,3.3,-1),11)),"lobby":(w3,d3,c((0,3.2,-1),15)),"bridge":(w4,d4,c((0,1.2,0),13,10,1.5)),"expo":(w4,d5,c((0,5,0),17)),"fall":(w4,d6,c((0,2.4,0),11)),"tower":(w4,d7,c((0,17,0),62)),"props":(w0,d8,c((0,2.1,0),11)),"roof":(w9,d9,c((0,2.2,0),9)),"safe":(w10,d10,c((0,2,0),10,0,1))}
ks=sys.argv[1:] or list(S); im=[pic(S[k][0],S[k][1],S[k][2],"sunny",1.) for k in ks]
import numpy as np
n=2 if len(im)>1 else 1
while len(im)%n: im.append(np.zeros_like(im[0]))
cv.imwrite("stories/lift_sheet.jpg",np.vstack([np.hstack(im[i:i+n]) for i in range(0,len(im),n)]),[1,88]); print(im[0].shape,len(im))
