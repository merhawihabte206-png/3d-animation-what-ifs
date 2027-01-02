import sys,os,time; R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(R); sys.path[:0]=[R,R+"/stories"]
from tudor import *
from engine.renderer import Renderer
import cv2 as cv
class L:  # no voice
    def voice(self,v,t): return .9 if v else 0
import tudor; tudor.FILM[0]=L()
def pic(world,draw,cam,light="sunny",t=1.,name="a",ext=11,w=540):
    a=cam; keys=[(x,*a) for x in (-1,0,2,3)]; s=Shot("s",0,keys,light=light,shadow=(tuple(a[1]),ext),sd=.16)
    sc=Scene(length=3,shots=[s],world=world,animate=draw,cast=(YOU,),cues=(),signs=("","",""),music=0)
    im=Renderer(sc,w,[]).draw(int(t*30),still=True); cv.imwrite(f"/home/user/long/ref/t_{name}.jpg",im,[1,90]); return im
if __name__=="__main__":
    T=time.time()
    def d1(m,t):
        actor(m,t,HENRY,(-2.2,0,0),.15,hands=((-.7,1.5,.5),(1.1,2.6,.5)),expr="determined"); actor(m,t,CLEVES,(.3,0,0),0,hands=((-.5,1.6,.4),(.7,2.9,.3)))
        actor(m,t,YOU,(2.4,0,.2),-.2,expr="surprised",hands=((-.3,2.5,.3),(.3,2.5,.3)),wear=("ruff",)); actor(m,t,RIZZLY,(4.5,0,0),-.3,expr="squint")
    def d2(m,t):
        for i,n in enumerate((1,2,3,5,6)): actor(m,t,WIVES[n],(-4.6+2.3*i,0,0),0,hands=((-.5,1.6,.4),(.5,1.6,.4)))
    def d3(m,t):
        guard(m,t,(-4.5,0,0),0); actor(m,t,SOMERS,(-2.2,0,0),.2,hands=((-.9,2.6,.3),(.9,2.6,.3))); court(m,t,[(0,0,0),(1.8,0,0),(3.6,0,0),(5.4,0,0)]); actor(m,t,COOK,(-6.6,0,0),.2)
    w=lambda m: ground(m,"#cfe0b0",(0,0,0),40,n=10)
    A=[pic(w,d1,view(V(.9,1.9,0),8.5,0,.4),name="c1"),pic(w,d2,view(V(0,1.8,0),9.6,0,.4),name="c2"),pic(w,d3,view(V(-.4,1.8,0),11,0,.4),name="c3")]
    cv.imwrite("/home/user/long/ref/lineup.jpg",np.vstack(A),[1,90]); print(round(time.time()-T,1),"s")
