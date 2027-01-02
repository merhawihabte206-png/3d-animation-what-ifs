import sys,os,time; R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(R); sys.path[:0]=[R,R+"/stories"]
from modern import *
from engine.renderer import Renderer
import cv2 as cv, tudor
class L:
    def voice(self,v,t): return .9 if v else 0
tudor.FILM[0]=L(); O=V(0,0,0)
def pic(world,draw,cam,light="sunny",t=1.,ext=13,w=540):
    a=cam; keys=[(x,*a) for x in (-1,0,2,3)]; s=Shot("s",0,keys,light=light,shadow=(tuple(a[1]),ext),sd=.16)
    sc=Scene(length=3,shots=[s],world=world,animate=draw,cast=(YOU,),cues=(),signs=("","",""),music=0); return Renderer(sc,w,[]).draw(int(t*30),still=True).copy()
g=lambda m: ground(m,"#cfe0b0",O,40,n=10)
def a1(m,t): dog(m,t,(-5,0,0),.3); dog(m,t,(-2.6,0,0),-.3,e="wide",ears=-1,wag=0); dog(m,t,(-.2,0,0),.5,"stand",e="happy",wag=1,walk=.4); dog(m,t,(2.4,0,0),.2,"lie",e="sad",wag=0); dog(m,t,(4.6,0,0),0,"beg",e="happy",wag=1,ears=1); you(m,t,(6.8,0,0),-.2)
def a2(m,t): cat(m,t,(-5,0,0),.2); cat(m,t,(-3.2,0,0),0,wave=1,e="happy"); cat(m,t,(-1.2,0,0),.9,"stand",walk=.5); cat(m,t,(1,0,0),.2,"loaf",e="sleepy"); box(m,(3,.6,0),(2,1.2,.6),RED); cat(m,t,(3,1.25,0),0,"peek"); squirrel(m,t,(5,0,0),-.2,1.4,arm=1)
def a3(m,t): bird(m,t,(-5,0,0),.3,"crow",s=1.3,talk=True,e="angry"); bird(m,t,(-3,0,0),.3,s=.9,talk=True); bird(m,t,(-1.6,0,0),-.8,s=.9); bird(m,t,(0,1.6,0),.6,s=.9,fly=1); bird(m,t,(1.4,1.2,0),.6,s=.9,fly=1,seed=2,bread=True); bird(m,t,(2.6,0,0),0,"sparrow",s=.6); bee(m,t,(3.6,1.5,0),1.5,.5); dumplingbox(m,(4.8,0,0)); soup(m,t,(6.2,0,0)); sock(m,(-6.3,1.5,0))
def a4(m,t): [actor(m,t,w,(-6.6+1.9*i,0,0),0,hands=((-.5,1.6,.4),(.5,1.6,.4))) for i,w in enumerate((SUIT,LADY[0],LADY[1],BIGGUY,TEEN[0],TEEN[1],TEEN[2],MUM))]
def a5(m,t): [actor(m,t,w,(-6.6+1.9*i,0,0),0,hands=((-.5,1.6,.4),(.5,1.6,.4))) for i,w in enumerate((CHEF,KID,NANA,ELDER,PRES[0],PRES[1],SCIENTIST,STAFF[2]))]
def a6(m,t): elephant(m,t,(-5,0,-2),.2,1,trunk=.9,ears=1); bubble(m,(0,3.6,0),"SOPA",.5); bubble(m,(3,3.6,0),"ㅋㅋㅋ",.5,"ko"); bubble(m,(0,1.7,0),"بحبك",.6,"ar",tail=1); bubble(m,(3,1.7,0),"食多啲!",.5,"zh"); bubble(m,(6.2,2.6,0),"ĂN CƠM CHƯA?",.3); glyphs(m,(6.2,1,0),2,5)
if __name__=="__main__":
    k=sys.argv[1]; c=lambda y=1.5,d=10.5:view(V(0,y,0),d,0,.5)
    if k=="cast": A=[pic(g,a1,c(1.2,11)),pic(g,a2,c(1.,10)),pic(g,a3,c(1.,10)),pic(g,a4,c(1.9,11.5)),pic(g,a5,c(1.9,11.5)),pic(g,a6,c(2.4,12.5))]
    else:
        y=lambda x,z=1.5,**q:(lambda m,t:you(m,t,(x,0,z),0,**q))
        def h1(m,t): frontdoor(m,t,O,.0,0); cat(m,t,cat_behind_sofa(O),0,"peek"); you(m,t,(1,0,1.2),.6,expr="surprised"); dog(m,t,(3.2,0,1),-.7,e="wide"); sheet(m,fridge_note(O),(),s=.6); glyphs(m,fridge_note(O)+V(0,0,.03),3,4,.16)
        def h2(m,t): bus_view(m,t,O); [actor(m,t,w,bus_seat(i,O),0,seat=1.15,id=f"p{i}") for i,w in ((0,TEEN[0]),(1,TEEN[1]),(2,TEEN[2]),(4,BIGGUY),(6,LADY[0]),(7,LADY[1]))]; you(m,t,(0,0,1.4),.3); ledsign(m,O+BSIGN,"MIRA",.55); actor(m,t,MUM,bus_seat(8,O),0,seat=1.15)
        def h3(m,t): actor(m,t,CHEF,cook_spot(O),.3,hands=((-.9,2.9,.3),(.9,2.7,.5)),expr="determined"); you(m,t,(1.5,0,-.55),0,seat=1.); soup(m,t,(1.5,1.35,.6)); actor(m,t,KID,(7,0,-.55),0,seat=1.25); phone(m,(7,2.,.4),rot(pi),.9)
        def h4(m,t): bigwindow(m,t,O,.6); [flagpole(m,t,(x,0,-4.6),c) for x,c in ((-5.2,("#2f7fb8","#ffffff","#ffc83a")),(5.,("#c8202f","#ffe28a","#49a35c")))]; actor(m,t,PRES[0],pres_spot(0,O),1.2,seat=1.15,expr="determined"); actor(m,t,PRES[1],pres_spot(1,O),-1.2,seat=1.15,expr="determined"); you(m,t,(0,0,-1.5),0,seat=1.25,wear=("headphones",)); sign(m,V(9.2,5.5,-5.2),"DERRIÈRE",.62); actor(m,t,SUIT,(6.6,0,-3.),-.5)
        def h5(m,t): steeldoor(m,t,O,0); you(m,t,(0,0,-1.3),0,seat=1.1); openbook(m,(0,1.55,.0),tilt(-1.15),.8,left="soup"); bird(m,t,crow_spot(O),.5,"crow",s=.9); ledsign(m,LDOOR+V(0,5.3,.1),"DIE",.6,"#5dff8f"); actor(m,t,SUIT,(3.6,0,.5),-.6)
        def h6(m,t): actor(m,t,ELDER,(-.8,0,-1.05),0,seat=1.); you(m,t,(.9,0,-1.05),0,seat=1.); [bird(m,t,(-3+1.1*i,0,1+.6*sin(i*3)),i*1.3,s=.7,seed=i,peck=1) for i in range(5)]; elephant(m,t,elephant_spot(0),0,trunk=.8); elephant(m,t,elephant_spot(1),0,trunk=.1); [bee(m,t,(-8+.5*i,1.6+.2*i,-1.4),1,seed=i) for i in range(3)]; squirrel(m,t,(4.5,0,1),-.3)
        def h7(m,t): citybus(m,t,(-8,0,4.5),word="BUS 9"); blackcar(m,t,(3.5,0,4.5)); truck(m,t,(13.5,0,4.8)); actor(m,t,SUIT,(0,0,0),0)
        def h8(m,t): actor(m,t,SUIT,(4.5,.3,1.4),2.9); you(m,t,(-3.5,.9,1.),.3,R=roll(.5),expr="surprised"); 
        def h9(m,t): globe(m,t,(-3,2.6,0),1.6); subscribe(m,t,(3,2.6,0))
        S={"1":(home,h1,view(V(1.5,2.5,-1),15,0,1.2),"gold"),"2":(bus,h2,view(V(0,2.9,-1),12.5,0,.5),"sunny"),"3":(restaurant,h3,view(V(0,2.7,-1),16,0,1.2),"gold"),"4":(summit,h4,view(V(1,3.2,-1),17,0,1.5),"noon"),"5":(lockedroom,h5,view(V(0,2.9,-1),12.5,0,1.),"candle"),"6":(park,h6,view(V(2.5,2.4,-1),21,0,1.5),"sunny"),"7":(city,h7,view(V(4,3.4,0),27,0,2.5),"sunny"),"8":(outside,h8,view(V(.5,3,0),15,0,1),"gold"),"9":(studio,h9,view(V(0,2.8,0),12,0,.5),"sunny")}
        A=[pic(S[x][0],S[x][1],S[x][2],S[x][3],ext=18) for x in k]
    while len(A)%2: A.append(np.zeros_like(A[0]))
    cv.imwrite(f"/tmp/claude-0/s/823822745135/scratchpad/look_{k}.jpg",np.vstack([np.hstack(A[i:i+2]) for i in range(0,len(A),2)]),[1,86]); print("ok",k)
