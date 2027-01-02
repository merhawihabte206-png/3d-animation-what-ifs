# Shot list for E05-bridge
Format: number, the word the shot starts on (word#n as printed by words.py) | where | what happens. Draw every shot; you may split a long one in two, never drop one.
A = the cabin, B = booth (grandma's room), L = lobby or hall, N = notebook page in a studio, S = a studio.
Letters: F.letters(("S", 0), ("SA", T)) with T = F.w("Sam") + .75 ; liftpanel lit="S" before T, "SA" after.
K = the shaky bridge V(300,0,0), W = the safe bridge V(450,0,0).
1 Step (start 0) | N | notebook shot, line 2 SCARE THEM, done=1. F.step(F.w("Step"), 2, "SCARE THEM").
2 Just | B | close GRAN: shows with thumb and finger "a little" (hands close together in front of her face), winks. Then her hand goes to a big lever (rod with red ball) on the desk.
3 The | A | on "jerks" the cabin jerks (jolt on everybody, bank, arms out), both grab the handrail behind them (y 1.98, z -2.1): surprised.
4 The#2 | A | lights flicker: four very short shots of about .35 s with the same camera, light "moon", "sunny", "moon", "sunny", both look at the ceiling.
5 Your | A | close YOU, hand on the chest; a red heart(...) as big as the head pumps in front of the chest (s 1 + .25*abs(sin(t*9))), cue thump on each beat (4 times).
6 And | B | GRAN leans to us, taps her temple with a finger, clever.
7 In | K | wide bridge over the river, swaying, one tiny person (LADY[0]) in the middle. Stamp "1974" (.5,.13).
8 two#2 | K | left cliff: SCIENTIST and GUY[2] (wear=("labcoat","glasses")) at K+V(-11.5,.15,.6) and (-10,.15,.6) with clipboards (sheet), wave LADY[0] onto the bridge.
9 a#3 | K | LADY[0] in the middle, full body, arms out to balance, bridge sways a lot (k=1.6).
10 high | K | very high camera looking down at her: view(K+V(0,0,0), 20, 15, 16).
11 She | K | GUY[0] comes walking shakily from the right; LADY[0] raises her hand: stop. He stops, surprised.
12 and#2 | K | closer: she gives him a paper: sheet(m,p,("CALL","ME"),eye3,.5) that both hands hold.
13 On#2 | S | four men GUY[0..3] in a row; on "half" two of them (0 and 2) lift phones to the ear, hearts above them, happy; the other two shrug. Stamp "SCARY BRIDGE" (.5,.12), red.
14 On#3 | W | GUY[3] and LADY[1] on the safe bridge, she gives him the same paper; he yawns, drops it over his shoulder on "nobody". Stamp "SAFE BRIDGE" (.5,.12), green. Phone quiet.
15 Scientists#2 | S | SCIENTIST and GUY[2] in lab coats nose to nose, both wave their papers and talk at the same time (talk="N"), determined.
16 But | S | YOU in the middle of an empty blue studio, a pink brain (6 pink balls in a cloud, with two little eyes) floats above your head and looks left and right.
17 Your#2 | S | closer: the heart pumps in front of YOU, the brain above looks down at it, shocked.
18 Your#3 | A | close YOU: the head goes left... right... up: searching (brain not here).
19 And#3 | A | YOU turns to SAM; the camera pans with the look; on "Sam" SAM turns to us with a smile, hearts, pink stars.
20 start at T-.15 | A | LETTER MOMENT: btn(1,A) lights up with A.
SECRET CAT: shot 14, loaf on the railing far left W+V(-3.6,1.36,-1.2), s .6.
