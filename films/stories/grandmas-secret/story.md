Film("grandmas-secret", ("", "YOU", "YOU")). World: street(m, O) at 0 (house door at x=-.6 and x=-9, church at x 8.5, red-door hall at x 23; pavement z -1..2.5) and hall(m, P) at V(200,0,0) (parallel bars at P, bar height 3.2, camera from +Z). Call red_doors(m, O, open) every frame in street shots. Crowd in the hall: crowd(m,t,hall_spots(P)). In the hall Grandma wears a leotard: use GG = who("Grandma", "#ffdcc0", "#8d63c9", "#ffd44a", "#e9e6f2", "#ff9aa0") with drop=("dress",), wear=("leotard",). YOU is a teen (.8). handbag(): hang it from the hand: handbag(m, b.hand[1] - V(0,.5,0)).
1 @0 hook: in front of the house (x about -.6): Grandma with handbag waves to YOU, smiling, a little bow of the head; arrow on GRANDMA (she is the one to watch in this film). Church steeple visible far right if possible.
2 @"and" 3.6: Grandma head and shoulders: looks left, looks right, then face becomes determined, she rolls her shoulders / flexes one arm.
3 @"Nice" 5.7: Grandma full body turns once around showing the dress (yaw ease).
4 @"Little" 6.8: close on the small handbag swinging from her hand.
5 @"Bye" 7.9: Grandma walks off to the right waving back over the shoulder, YOU at the door waves.
6 @"But" 8.7: close on the handbag bouncing as she walks; on "clank" (9.8) it jumps, clang, small stars, a dumbbell end (dumbbell(m,p,.6)) sticks out of the top. 
7 @"So" 10.7: Grandma walks right in front; behind her YOU sneaks on tiptoe, bent forward, hides behind a tree/lamp; arrow on YOU.
8 @"She" 12.9: wide side view: Grandma walks right past the church door without looking (church at x=8.5: walk from x 5 to 12); camera moves along.
9 @"and" 14.5: Grandma walks to the big red doors at x=23 (z from 1 to -2.2), they swing open (open eases 0 to 1), warm light; YOU watches from the side, surprised.
10 @"And" 16.3: hall wide: Grandma swings on the parallel bars: swing(m,t,GG,P, 1.15*sin((t-16.3)*4.2)); crowd behind; arrow on her at the start. whoosh on each swing. 
11 @"parallel" 18.1: closer, low camera, bigger swing up to a handstand (angle from -1.1 up to pi with ease), her face happy.
12 @"She" 19.3: she flips: flip(m,t,GG, a=P+V(0,3.,.0), b=P+V(3.2,.12,1.6), h=2.2, u, turns=1 or 2), whoosh, camera follows, land at 20.4.
13 @20.2..: landing: she stands on the blue mat, knees give a bit, thump, arms straight up, big smile, stars, confetti. (b's y .12 is the mat top.)
14 @21.2: crowd goes wild (cheer 1), YOU in front of them jaw dropped, hands on cheeks.
15 @23.1: Grandma hands YOU a big red gymbag: the bag moves from her hands to YOU's hands (both grab the handle).
16 @24.6: close on the bag side with the tag k=50 that says YOU, big and readable, above 60%, YOU's surprised face over it. pop sound.
17 @26.0 twist: YOU holding the bag, wide eyes to the camera, Grandma beside, arm round the shoulder, thumbs-up style raised hand and smile; behind them the parallel bars. arrow on YOU. Hold. chime.
