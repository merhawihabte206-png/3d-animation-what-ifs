import sys; sys.path.insert(0,'stories')
from lineup import *
w=lambda m: ground(m,"#cfe0b0",(0,0,0),40,n=10)
def d1(m,t):
    actor(m,t,HENRY,(-5,0,0),0,drop=("kingcoat",),wear=("armor",),hands=((-.9,1.6,.3),(.9,1.6,.3))); actor(m,t,HENRY,(-2.2,0,0),0,drop=("kingcoat","crown"),wear=("armorwide","helm"),id="a",talk=False)
    actor(m,t,HENRY,(.4,0,0),0,drop=("kingcoat","crown"),wear=("nightcap","nightshirt"),id="n",expr="sad"); actor(m,t,YOU,(2.8,0,0),0,wear=("nightcap","nightshirt")); box(m,(5,.5,-.3),(1.5,1,1.2),"#8a5630"); actor(m,t,PARR,(5,0,0),0,seat=1.); scroll(m,(7.4,2.4,0),("ARREST","THE","QUEEN"))
def d2(m,t):
    actor(m,t,ARAGON,(-4.6,0,0),0,wear=("helm",),drop=("gable",)); actor(m,t,DENNY,(-2.2,0,0),0); actor(m,t,JUDGE,(0,0,0),0,hands=((-.8,2.6,.4),(.8,2.6,.4))); guard(m,t,(2.4,0,0),0,2); chest(m,(4.8,1.2,.5),.0,0,.6); actor(m,t,YOU,(4.8,0,-.3),0,wear=("ruff","bulgeL","bulgeR"),grab=((4.25,1.5,.5),(5.35,1.5,.5))); sheet(m,(7,2.4,0),("RULE #1",)); board(m,(7,.8,0),"335",.7)
cv.imwrite("/home/user/long/ref/wears.jpg",np.vstack([pic(w,d1,view(V(1,1.9,0),12.5,0,.4),name="w1",ext=13),pic(w,d2,view(V(1,1.9,0),12.5,0,.4),name="w2",ext=13)]),[1,90])
