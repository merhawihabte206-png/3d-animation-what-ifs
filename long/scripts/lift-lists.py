"""Shot lists for E02..E17 -> eng/stories/lists/<part>.md"""
HEAD = "# Shot list for %s\nFormat: number, the word the shot starts on (word#n as printed by words.py) | where | what happens. Draw every shot; you may split a long one in two, never drop one.\nA = the cabin, B = booth (grandma's room), L = lobby or hall, N = notebook page in a studio, S = a studio.\n"
P = {}
P["E02-plan"] = """Letters: F.letters(("", F.w("letter"))) ; liftpanel lit="".
1 This (start 0) | B | starts close on the big screen: YOU and SAM stand stiff, looking away from each other. The camera pulls back (list of cameras) and we see GRAN and RAY at the desk in front of it, GRAN rubbing her hands, smiling. A reveal!
2 Your | B | close GRAN, holds the closed notebook up with both hands next to her face (box 1.1 x 1.4 x .15 purple with text3 "PLAN" on it; grab= its two sides), proud nod on "notebook".
3 In | N | the whole page, done=0. Line 7 is taped. Title big. Slow push in.
4 The#2 | N | a yellow bar (see guide) jumps down line by line 1 to 7 from "seven" to "steps" end; stamp "7 STEPS" (.2,.14) on "seven".
5 Six | N | closer, the camera slides down along lines 1 to 6 (view at line 1, then line 6), three little stars.
6 Step | N | very close on line 7: the tape (line middle at -1.48). On "taped" one corner of the tape lifts a tiny bit (peel .04 is the most, more shows the words!) and slaps back; a question(m, ...) mark pops above it. Stamp "TAPED SHUT" (.5,.14) on "taped".
7 The#3 | B | GRAN leans to the mic, one finger up, sweet smile, strict on "after" (determined). RAY behind her shoulder looks sideways at her.
8 Not#2 | A | YOU and SAM both look up at the speaker, arms half up, YOU gulps (surprised). The panel is in the picture.
9 And | A | close on the panel: the camera glides down the seven dark buttons btn(0) to btn(6).
10 Every | S | a big dark bigbtn (s 2.2) in the middle; GRAN's hand not needed. On "lights" it lights with "?" and stars, chime; on "letter" it swells a little (s +.15).
11 Seven#4 | S | seven big bigbtn in a row (x -5.4..5.4, 1.8 apart, s 1.2) pop in one after the other, dark; on "letters" all light up with "?".
12 Put | S | the same seven slide close together into one tight row (1.35 apart) with a thump on "together".
13 you'll | A | YOU and SAM from the chest up. YOU turns slowly to SAM, squint. SAM looks away to the other side and up, whistling (note(m,t,p) notes), very innocent. Slow push in on SAM until the end.
SECRET CAT: booth, loaf on the cupboard at B+V(-6.3,2.9,-3) s .8 in shot 1 (only if the picture is wide there)."""
P["E03-button"] = """Letters: F.letters(("", 0), ("S", T)) with T = F.w("watching") + .75 ; liftpanel lit="" before T, "S" after.
Here L = the hall on YOUR floor: lobby(m,L,False), sign "5", stamps of time.
1 Step (start 0) | N | notebook shot, line 1 SAME ELEVATOR. F.step(F.w("Step"), 1, "SAME ELEVATOR").
2 Get | L | wide, doors open, SAM inside at L+LS looking at the ceiling. YOU walks from the left front to L+LY (go), SAM makes room.
3 Easy | B | GRAN, relaxed, snaps her fingers, looks at us.
4 She | B | close GRAN with a gold stopwatch (cyl gold, white face, tilt(1.57), red hand that turns) in her hand, presses it on "timed".
5 Every | L | the doors slide open on "doors" (open 0 to 1, chime). Stamp "8:14 AM" (.2,.16) from "eight" to "Remember". YOU stands left in front, back half to us (yaw 2.4), looks in; SAM is ALREADY inside in the middle, waves and smiles on "already".
6 Remember | L | same but the camera jumps closer to SAM between the doors. Stamp "ALREADY INSIDE" (.5,.13) on "Already#2", red_arrow above SAM's head. This is clue number one: make it big.
7 You#2 | A | YOU steps in beside SAM: both stare straight ahead. Silence. Sweat.
8 You#3 | A | close YOU: surprised, head shakes fast, sweat.
9 And#2 | A | close on the close button: a hand (ball .17 skin + yellow sleeve rod coming from the left below) hits it again and again (close_=abs(sin(t*14))), each hit a pop; the camera shakes a little.
10 again | A | behind: YOU hammers the button with one hand (stand at A+V(1.9,0,-.9), yaw .9), SAM at A+V(-1.2,0,-.3) watches from the left, one eyebrow (neutral, turn .5).
11 About | S | the close button as a giant hero: cyl r 1.9 white with > < on it, slowly turning a little (rot(.3*sin t)), a red question mark.
12 it | S | the same button from the side: a wire goes from it to the right... and ends at a plug that hangs in the air next to a flower pot. Stamp "DOES NOTHING" (.5,.13) on "nothing", thump.
13 That's | S | closer on the hanging plug, it swings. Stamp "THAT'S REAL" (.25,.2), green.
14 The#4 | L | the doors stand wide open, ELDER with a cane (rod) walks in very, very slowly from the right (go), GUY[0] waits inside and holds the door, KID runs in after.
15 so#2 | A | close YOU looks at the button, hopeful.
16 that#3 | S | the giant button again: on "decoration" it gets a big red bow (two hearts turned or two balls and a knot) and little flowers around it, confetti. Stamp "DECORATION" (.5,.13).
17 You've | A | YOU punches the little button that now wears a tiny red bow, tongue out, sweat, whoosh lines, tired on "months".
18 And#4 | A | SAM beside YOU has watched everything, hand in front of the mouth, trying not to laugh; on "watching" YOU freezes and turns the head slowly to SAM.
19 start at T-.15 | A | LETTER MOMENT: btn(0,A) lights up with S.
SECRET CAT: shot 7, sitting in the left back corner A+V(-3.55,0,-1.55), s .6."""
P["E04-ray"] = """Letters: F.letters(("S", 0)) ; liftpanel and tv lit="S".
1 Nana (start 0) | B | both: RAY turns to GRAN with open hands, GRAN looks calmly ahead and knits or stirs tea (a goblet).
2 Thirty | B | close RAY: thumb on his chest, grumpy and proud.
3 This#2 | B | RAY shakes his head, arms crossed in front, determined.
4 Look | B | RAY points with his thumb at the big screen behind him; the camera goes closer to the screen: YOU and SAM stiff as boards.
5 They're | S | two floor lamps side by side (rod, round foot, shade solid(...)), left with a yellow hoodie-coloured shade and right with a red one; on "lamps" both switch on (glowing ball), and YOU and SAM stand next to them in exactly the same stiff pose.
6 Raymond | B | close GRAN, does not even look, holds out a dumpling to the right.
7 Eat | B | both: the dumpling is in RAY's mouth (dumpling at his mouth, cheeks bulgeL bulgeR), he stares, hurt; GRAN pats the desk.
8 That's | B | RAY alone, waves with two fingers at his cap, chews. F.tag "RAY".
9 He's | B | the desk from above: a hand (RAY's, blue sleeve) slaps the five-dollar bill on the desk on "five" (thump), dust stars.
10 that | B | close RAY: leans back, grins, shakes his head slowly, finger wagging: no, no, no.
11 Not | A | YOU and SAM back to back, as far apart as possible, both look at the walls; the gap in the middle gets bigger on "Not#2" (they slide apart).
12 Watch | B | very close on the five dollars on the desk: red_arrow above it, a slow gleam (stars).
13 And | S | the big subscribe button (subscribe) in the middle; the cat's paw (paw) comes from the right and presses it on "subscribe", bell sound chime, stars.
14 when | N | very close on the taped line 7: two fingers (balls, skin) pull a little at the corner of the tape (peel at most .04) and let go: slap (pop).
SECRET CAT: only her paw in shot 13."""
P["E04b-wall"] = """Letters: F.letters(("S", 0)) ; liftpanel lit="S".
C = a second cabin (cabin at V(450,0,0), liftpanel lit="" sign="3") for the TV story.
1 She (start 0) | B | close GRAN, sly smile, finger up, taps her head on "test".
2 You#2 | C | four people from the front: GUY[1], LADY[0], GUY[3], LADY[1] in a row, all stare straight at us, bored, tiny sway.
3 faces | C | same four, closer: on "faces" all four heads snap to the front at the same time (they looked left and right before), thump.
4 Nobody | A | YOU alone looks at us, shrugs with both hands up.
5 In#2 | S | an old TV set (big brown box 5x3.8, glass front, two antenna rods): on the glass the words "1962" with text3, glowing flicker. Stamp not needed.
6 sent | C | three actors GUY[1], LADY[0], GUY[3] in a row, a gap in the middle; they wink at us. GUY[2] (glasses, orange hair) walks into the gap with a smile (from the front, go).
7 they | C | on "turned" the three actors turn around together (yaw 0 to pi) and face the wall. GUY[2] stays facing us, confused.
8 And#3 | C | close GUY[2]: eyes and head dart left, right, left. sweat.
9 slowly | C | GUY[2] turns around in three little steps until he too faces the wall on "around#2"; the others stand still.
10 Because | C | four backs; GUY[2]'s head peeks back over the shoulder (yaw 2.5, turn .5) at us, ashamed, and quickly turns back on "weird".
11 So | A | GRAN and her card club NANA, ELDER, LADY[1] march into the elevator; YOU (left, A+V(-2.6,0,.3)) and SAM (right, A+V(2.1,0,.3)) get squeezed to the sides. GRAN holds a fan of cards (fan_cards).
12 Everybody#2 | A | on "faced#2" the four old friends turn to the back wall together. YOU and SAM still face us, look at the backs, then at us.
13 And#4 | A | close on YOU between the backs, puzzled.
14 You. (the 4th) | A | wide: YOU and SAM both, at the very same time, turn around to the wall from "At" to "same" (yaw 0 to pi, same ease). Six backs in a row. Start this shot at F.w("You", 4).
15 second | A | in the row of backs GRAN turns only her head and shoulders to us (yaw 2.6 going to .5) with a huge happy grin.
16 And#6 | A | close GRAN, looks at us; on "yes" one big nod. Stamp "YES." (.5,.14), pink.
17 Said#2 | B | GRAN at her desk shakes a hand that comes in from the RIGHT edge of the picture: only an arm in a RED sleeve (rod red #e8483f r .16 and a ball hand #e3a878) is seen, never who it is. This is the big clue. A question mark (question) above the hands. RAY is not in the room.
18 Keep | B | very close on the two shaking hands with the red sleeve; stamp "CLUE #2" (.25,.16), yellow.
SECRET CAT: shot 2, looks out from behind GUY[3]'s legs at the back wall (sit, s .5)."""
P["E05-bridge"] = """Letters: F.letters(("S", 0), ("SA", T)) with T = F.w("Sam") + .75 ; liftpanel lit="S" before T, "SA" after.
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
SECRET CAT: shot 14, loaf on the railing far left W+V(-3.6,1.36,-1.2), s .6."""
P["E06-otis"] = """Letters: F.letters(("SA", 0)) ; liftpanel lit="SA". X = expo at V(300,0,0): expo must be drawn inside the shots (drop and cut change).
1 And (start 0) | A | YOU clings to the handrail in the left corner, knees shaking (bob), looks at the floor; on "no" SAM shakes the head kindly.
2 You | A | close YOU: eyes wide, breathes; stamp "YOU CAN'T FALL" (.5,.13), green, on "can't".
3 In | X | very wide: the great glass hall, OTIS high on his open platform, a row of 7 people (GENT 0..3 with id="a1".. for copies) with their backs to us. Stamp "NEW YORK, 1854" (.5,.1).
4 a | X | closer to OTIS: tips his hat (hand at the hat) and bows on his name. F.tag "ELISHA OTIS".
5 high | X | from behind and below the crowd: view(X+V(0,4.6,0), 15, 12, -2.5): heads look up, one man points.
6 And#2 | X | the crowd from the FRONT, GENT 0..3 and two copies at z 3 facing us, they look up (nod -.25), hold their hats, worried; slow push in.
7 had | X | close on the rope above the platform: view(X+V(0,9.8,-2), 6); on "cut" cut=True, a white whoosh line crosses it, the rope end jumps up, crack.
8 cut + .45 | X | the crowd again, close: three faces, mouths open, hands to the cheeks. (a word+time start is fine)
9 It | X | OTIS full figure: on "dropped" the platform falls (drop 0 to 1 within .18 s), he bounces with knees and arms, hat hops up; whoosh.
10 And#3 | X | on "stopped": clang, red brakes stick out left and right; he looks down, looks at us, then spreads his arms wide. 
11 His | X | close on the right brake: view(X+V(2.3,5.3,-1.8), 3.4, -8): the red brake sits in the toothed rail, sparks (stars). Stamp "SAFETY BRAKE" (.4,.14).
12 Elevators | X | everybody throws their hats up (drop=("tophat",) and hats as solids are too much work: use confetti and arms up), OTIS waves.
13 So | A | YOU lets go of the handrail, wipes the forehead, breathes out, smiles.
14 you#2 | A | both stand side by side, look at us, at the floor, at us.
15 is | A | dramatic zoom on YOU's terrified face; stamp "SMALL TALK" (.5,.13), red, thump on "small"; SAM opens the mouth to say something.
SECRET CAT: shot 3, tiny, sits on the platform next to OTIS (X+V(1.5,5.2,-1.6), s .5)."""
P["E06b-jump"] = """Letters: F.letters(("SA", 0)) ; liftpanel lit="SA". J = falling elevator V(300,0,0) (fallcab drawn in the shot), T = tower V(450,0,0) (drawn in the shot).
1 And (start 0) | A | close YOU: looks at the floor, at the ceiling, at us; finger on the chin.
2 because | S | five people in a row (GUY[0], LADY[0], BIGGUY, NANA, KID), each with a question mark above the head (question), all with a finger on the chin, all nod on "everybody".
3 If | J | v=14: YOU and SAM inside, hair up feeling: both feet a little off the floor, arms up, surprised.
4 should | J | YOU looks at us with a clever idea: crouches (at y -.5) and jumps high on "jump" (y up to 1.1), lands.
5 No | J | freeze in the air (no movement), v=0, stamp "NO." (.5,.16), red, thump.
6 You#2 | J | v=14 again, YOU presses the face to the floor... simpler: kneels, looks down, knocks on the floor, no window; a question mark; shrugs on "time".
7 And#2 | S | comparison: on the left a little elevator (box gold 1.8x2.2 with a door) with a long red arrow (rod + cone) down, on the right YOU (s .6) in jumping pose with a yellow arrow down that is almost as long. Labels with sign(): "ELEVATOR" and "YOU". The arrows grow from "almost" to "fast".
8 Plus | J | v=0: YOU jumps; on "head" the head hits the ceiling (thump, stars, y so that the head is at 4.7), SAM looks up, hand on the mouth.
9 The#3 | T | the tall tower, the red elevator at the very top (fl=1). Slow move from the whole tower up to the top.
10 was | T | the red elevator glides down the glass shaft from fl 1 to .05 between "seventy-five" and "floors" end + .5; the camera goes with it. Stamp "75 FLOORS" (.24,.16).
11 New | T | whole tower, calm, light "gold". Stamp "NEW YORK, 1945" (.5,.1) until "Her".
12 A | T | the top of the tower in soft "dusk" light with two small gray clouds (cloud) drifting. Quiet. NO plane, no fire, no crash.
13 Her | S | BETTY in her red operator jacket and hat next to a gold elevator door (box), looks at us, warm light "gold", F.tag "BETTY LOU OLIVER".
14 She | S | closer: a small smile, she touches her hat.
15 She#2 | S | BETTY holds a big gold trophy (trophy) in both arms, hearts, stars on "record". Stamp "STILL THE RECORD" (.5,.12).
16 You#5 | A | close on both: YOU and SAM turn their heads to each other, slowly, the same idea.
17 And#5 | A | wide: both crouch, and on "jump#2" both jump at the same time (y .9), land together: thump, jolt, the lamp light wobbles; they stand still and listen; both shrug on "check".
SECRET CAT: shot 17, in the left back corner she also hops (hop=) at the same time, s .6."""
P["E07-food"] = """Letters: F.letters(("SA", 0), ("SAM", T)) with T = F.w("wedding") + .35 ; liftpanel lit="SA" before T, "SAM" after. R = roof V(300,0,0).
1 Step (start 0) | N | notebook shot, line 3 FEED THEM, done=2. F.step(F.w("Step"), 3, "FEED THEM").
2 The | A | camera low, looks up at the hatch; it swings open on "opens" (squeak), light falls in; YOU and SAM below look up, hands up.
3 In#2 | R | FIRE (firefighter) kneels next to the hatch hole and turns a big bolt with a wrench (simple: rod). Stamp "REAL: BOLTED FROM OUTSIDE" (.5,.12) size .8.
4 Good | R | GRAN stands there instead, proud, hands on the hips, the basket with dumplings next to the hole; wind.
5 And | A | the basket comes down on its string from A+HATCH (y 5.4 to 2.3 between "down" and "string"), YOU and SAM follow it with their heads and lift their hands.
6 ONE | R | GRAN bends over the hole (lean .35), one finger up, strict and loving.
7 You | A | both hold ONE plate together in the middle (white cyl r .6 h .08 with 4 dumplings at A+V(-.3,1.75,.35); grab= so both touch its edge) and look at it, then at each other.
8 One#3 | A | close on the plate with four dumplings and two hands; on "accident" one hand takes a dumpling.
9 In#3 | S | SCIENTIST in the middle with a clipboard, left table: GUY[0] and LADY[0], right table: GUY[1] and GUY[2], empty plates; he points left and right. F.tag "CHICAGO".
10 Some | S | the left table: both get the same red cake (cake, s .8), they smile at each other.
11 Some#2 | S | the right table: one gets a cake, the other an onion (onion). They look at each other's food, squint.
12 The#6 | S | the left pair shakes hands over the table, hearts; then the camera moves to the right pair: backs half turned. Stamp "MORE TRUST" (.28,.14), green, on "trusted".
13 So#2 | A | both chew: cheeks full (bulgeL, bulgeR), heads bob in the same rhythm.
14 You've | A | close YOU with wear=("sauce",), does not know it, smiles.
15 Sam's | A | close SAM with wear=("sauce",), does not know it either, smiles.
16 And#2 | A | both look at each other, see it, quickly look away, lips pressed (neutral), shoulders shake.
17 That's | A | the same picture becomes a wedding: YOU and SAM side by side in front of us holding the plate like a wedding cake, sauce on both chins, confetti, a small heart arch (9 hearts in a half circle above them), cheer. The panel is in the picture (camera like `both`, a bit wider, looking a little right): M lights up at T with chime and stars. Stamp "BASICALLY A WEDDING" (.42,.1) size .8.
SECRET CAT: shot 13, on the floor behind them, chews too: sits at A+V(-3.4,0,-1.5), s .6, happy."""
P["E08-quiet"] = """Letters: F.letters(("SAM", 0), ("SAMK", T)) with T = F.w("stop") + .25 ; liftpanel and tv lit="SAM" before T, "SAMK" after.
1 Step (start 0) | N | notebook shot, line 4 NO PHONES, done=3. F.step(F.w("Step"), 4, "NO PHONES").
2 Take | A | YOU stretches on tiptoe and holds the phone up high in every corner (arm up, moves left and right), SAM does the same on the other side.
3 No | S | a giant phone (bigphone(m,p,3,5)) with a red sign "NO SIGNAL" on the screen.
4 One | S | same phone: "1%" big in red (text3) with a nearly empty battery (boxes); on "Gone" the screen goes black (black box in front) with a pop.
5 And | A | wide, slow push in: both stand with hanging arms, look at their dead phones, then at the walls. Nothing else. On "very" a tiny cough movement of YOU.
6 One#2 | A | close YOU, eyes to the side. Stamp "1" (.2,.2) size 1.6.
7 Two | A | close SAM, eyes to the other side. Stamp "2" (.8,.3) size 1.6.
8 Three | A | close on the speaker grille, silent. Stamp "3" (.2,.2).
9 Four#2 | A | both, as far apart as they can. Stamp "4" (.5,.16) red, thump.
10 That's | A | close YOU, sweat, pulls at the collar. Stamp "4 SECONDS" (.5,.13) on "Four#3".
11 In | S | SCIENTIST with a big stopwatch (gold cyl, white face, turning red hand); behind him two pairs GUY[0]+LADY[0], GUY[1]+LADY[1] chat with moving hands; on "silence" everybody freezes and looks at the watch.
12 make | S | GUY[2] alone in the middle, the others turn their backs; he gets sad and small (s goes .95 to .85).
13 You | B | the big screen: YOU and SAM silent; on "forty" stamp "40 SECONDS" (.5,.13), red.
14 Forty | B | RAY jumps up from his chair (stand at B+V(1.9,0,-1)+up*.0, arms up, hops), GRAN stays seated.
15 Pay | B | RAY holds his open hand right under GRAN's nose, wiggles the fingers.
16 Wait | B | very close GRAN: does not move, one finger goes up slowly, tiny smile.
17 And#2 | A | close SAM: lips tight, cheeks full (bulgeL,bulgeR), shoulders shake; on "snorts" it bursts out (surprised to smile, lean forward), pop.
18 And#3 | A | close YOU: the same, bursts on "snort".
19 And#4 | A | both laugh with the whole body: bend, hold their bellies, hang on the handrail, heads back (expr smile, never blink).
20 and#5 | B | RAY and GRAN look at each other; RAY shrugs, hand still open; GRAN closes his fingers.
21 nobody#2 | A | both have slid down to the floor (sitting, y -1.45), laughing, shoulder to shoulder; the camera shows the panel on the right: K lights up at T, chime, stars.
SECRET CAT: shot 5, in the left back corner, yawns (sleepy), s .6."""
P["E09-floor"] = """Letters: F.letters(("SAMK", 0)) ; liftpanel lit="SAMK". Both sit on the floor (y -1.45) for the whole part, backs to the wall, side by side.
1 Okay (start 0) | A | both on the floor still laughing; SAM wipes a tear, turns to YOU and lifts a hand: hi.
2 I'm | A | close SAM, warm smile, hand out to shake.
3 This | A | close YOU: the smile freezes, eyes wide, sweat starts.
4 Say | S | inside YOUR head: a red-lit studio (wall "#c8434f"), five little YOUs (you(...,id="y1"...), s .55) run in all directions with papers in the air, bump, one pulls a big alarm bell; cue clang. Full of movement.
5 Eleven | S | one little YOU slams on a big red button (bigbtn red "GO"); the others push a giant lever. On "Go" a whoosh.
6 You | A | very close YOU: deep breath, mouth opens, lean forward... slow push in, silence.
7 floor - .15 (absolute: F.w("floor") - .15) | A | both on the floor: the bubble "FLOOR." pops above YOU (thump). SAM blinks (neutral). YOU closes the eyes in shame after .5 s (sad).
8 You#2 | A | close SAM: laughs softly, head tilted, points at YOU on "last".
9 Sam#2 | A | close YOU: looks at SAM, then at us, mouth open; on "REMEMBERS" fireworks: stars behind the head in three colours, hearts, the camera pushes in fast, chime.
SECRET CAT: shot 7, sits at the far left corner A+V(-3.6,0,-1.6), paw over the eyes is not possible: just sleepy eyes, s .6."""
P["E10-cards"] = """Letters: F.letters(("SAMK", 0)) ; liftpanel lit="SAMK". In the cabin both sit on the floor (y -1.45) side by side.
1 Step (start 0) | N | notebook shot, line 5 QUESTIONS, done=4. F.step(F.w("Step"), 5, "QUESTIONS").
2 Thirty-six | A | the hatch is open, 36 question cards (qcard "?" s .5, different turns with roll and rot) rain down from "fall" on and lie around; both hold up their hands and look up. Camera shows hatch to heads.
3 And | A | close YOU with one card in the hand, a second card slowly lands on the head. Stamp "THEY'RE REAL" (.5,.13), green.
4 In | S | SCIENTIST (the psychologist) behind two chairs; GUY[0] and LADY[0] sit down opposite each other (chairs yaw 1.2 and -1.2, seat), stiff. F.tag "THE 1990s".
5 with | S | closer: a tall stack of cards between them; LADY[0] reads one, GUY[0] answers, hands move. Stamp "36 QUESTIONS" (.5,.12).
6 for | S | a big round clock behind them, the red hand turns three quarters round; they lean closer and closer. Stamp "45 MINUTES" (.5,.12).
7 They | S | both walk towards us out of a door, shoulder to shoulder, laugh.
8 than | S | another pair, GUY[1] and GUY[2], next to each other, stiff; a bubble "NICE WEATHER." over one, "YES." over the other.
9 One | S | GUY[0] and LADY[0] as a bride and groom: she with a veil (white ball cloth on the head) or flowers, he with a bow tie, heart above, confetti. Stamp "ONE PAIR GOT MARRIED" (.5,.12) size .85.
10 When | A | SAM on the floor reads a card out loud (qcard back held in both hands), looks over it at YOU on "yourself".
11 Oh | A | very close YOU: face falls (surprised), shakes the head a little.
12 This | S | YOUR shower: blue tile wall, a shower head on a rod, falling drops (small blue balls), a curtain on both sides, steam; YOU sings with closed happy face into a brush as a microphone, notes fly. Cut off at the chest by a bathtub edge (white box).
13 Loud | S | the same, closer: arms wide, full voice, big red notes, drops fly.
14 Oh,#2 | A | close SAM: big grin, pulls up one eyebrow, points upwards.
15 The#6 | S | a house cut open, two rooms one above the other: upstairs YOU sings in the shower (y +5.2), a fat pipe (rod r .25, orange) runs down through the floor to the room below, where SAM sits in an armchair (chair) next to the pipe, ear at it, moves the head to the music; notes slide down the pipe. The camera moves down with the pipe from YOU to SAM until "place".
16 I#2 | A | both on the floor: SAM conducts with both arms and moves the lips; YOU hides the face in both hands (grab at the cheeks), then peeks out.
SECRET CAT: shot 15, on the back of SAM's armchair or next to it, s .6, loaf."""
P["E11-sing"] = """Letters: F.letters(("SAMK", 0), ("SAMKN", T)) with T = F.w("onions", 2) + .55 ; liftpanel and tv lit="SAMK" before T, "SAMKN" after. In the cabin both stand again.
1 So (start 0) | A | YOU stands with a card rolled as a microphone, one arm out, sings with all you have; notes. SAM sits? no: stands beside and claps.
2 Badly | A | close YOU: eyes up, mouth wide; red notes fall down broken; the lamp flickers; squeak.
3 Sam | A | SAM grabs the microphone (the card), sings with a big gesture, worse: purple notes, YOU holds the ears and laughs.
4 And | B | GRAN stands up at the mic, one hand on the heart, sways; gold notes come out.
5 does | B | very close GRAN: the high part: head back (nod -.3), arm up high, on "high" the goblet on the desk cracks (crack) and RAY's cap hops.
6 I'm | B | close RAY: lower lip, two big tears (blue balls) run down, sad, wipes the nose with the sleeve.
7 I | B | RAY holds up one whole onion, very serious, nods; tears go on.
8 Ray | B | both: the desk is empty except the five dollars and that one round onion, no knife, no board. GRAN gives him her handkerchief (white sheet) without looking. He blows his nose.
9 start at T-.35 | A | LETTER MOMENT: btn(4,A) lights up with N.
SECRET CAT: shot 4, on the cupboard B+V(-6.3,2.9,-3), s .8, sways with the song (turn=.3*sin(t*3)), if it is in the picture."""
P["E11b-rescue"] = """Letters: F.letters(("SAMKN", 0)) ; liftpanel and tv lit="SAMKN". H = hall lobby(m,H,False) at V(300,0,0), sign "3 1/2", doors closed (open=0).
In the cabin the doors are where the camera is: when somebody knocks, YOU and SAM look straight at us.
1 And (start 0) | A | both dance and sing side by side, arms up; on "knocks" (three thumps) they freeze in the silliest pose and stare at us.
2 From | H | outside: FIRE in front of the closed elevator doors knocks with his fist (arm up, yaw 2.3 so that we still see some face, or stand sideways yaw 1.3 at H+V(-1.9,0,-2.6)), three knocks, doors shake.
3 Fire | H | FIRE from the chest up, next to the doors, hands at the mouth like a trumpet, shouts to the right at the doors; whoosh lines.
4 We'll | H | he turns to us, proud, thumb on the chest, one finger up on "one".
5 One#2 | A | close YOU: still in the silly pose, slowly lets the arms fall; smile goes to neutral.
6 An | A | flashback, light "gold": YOU alone on the knees, arms thrown up, tears of joy (sweat), stamp "ONE HOUR AGO" (.5,.13).
7 And#2 | A | close YOU turns the head to SAM, soft face.
8 And#3 | A | close SAM turns the head to YOU, soft face, a small smile.
9 And#4 | A | both from the waist up, turn to us at the same time, breathe in, chests up, hands go to the mouth.
10 TAKE | A | both shout at us with the whole body, leaning towards the camera, hands like trumpets, the camera shakes and pushes in; white whoosh lines around; whoosh.
11 TIME + .75 (absolute) | H | FIRE jumps back, arms up, helmet tilts; looks at us, shrugs and tiptoes away to the left.
12 And#5 | B | RAY looks at the screen, speechless; slowly takes the five dollars out and lays them on the desk on "table" (fiver in his hand, then on the desk; pop). GRAN eats a dumpling and does not look.
SECRET CAT: shot 11, sits at the plant on the left H+V(-3.3,0,-2.2), s .7, looks after the firefighter."""
P["E12-dark"] = """Letters: F.letters(("SAMKN", 0)) ; liftpanel lit="SAMKN". From shot 3 on the cabin is dark: light "moon". Z = the lonely elevator: fallcab(m,t,Z,0) at V(300,0,0).
1 Step (start 0) | N | notebook shot, line 6 LIGHTS OUT, done=5. F.step(F.w("Step"), 6, "LIGHTS OUT").
2 Turn | B | GRAN reaches for a big switch on a box on the desk and pulls it down on "light" (clang); then a cut 0.15 s later:
3 light + .2 (absolute) | A | dark, "moon": YOU and SAM stand still, two blinks, look up.
4 In | Z | NICK in his elevator, light "gold", presses a button, whistles, briefcase (handbag) in hand. Stamp "NEW YORK, 1999" (.5,.1).
5 on | Z | closer: a jolt on "stopped" (clang); he looks up, presses again and again.
6 He | Z | he walks up and down (x = 1.3*sin(t*1.5)), jacket off is not needed. Stamp "41 HOURS" (.5,.12) on "forty-one".
7 Alone | Z | very far away: view(Z+V(0,2.4,0), 34): the little lit box in the huge dark shaft. Light "moon".
8 All | Z | NICK sits on the floor against the wall (y -1.45), head on the hand, sad; slow push in.
9 That's | Z | close NICK, looks at us. Stamp "THIS REALLY HAPPENED" (.5,.12) size .8.
10 And | A | "moon": YOU and SAM sit on the floor side by side (y -1.45), look ahead.
11 you#2 | A | close YOU, thoughtful, a small breath.
12 Forty-one#2 | A | wide and still: two small figures on the floor in the dark, much empty space.
13 And#3 | A | close YOU turns slowly to the side where SAM is.
14 Every | A | flashback in "sunny" light: YOU and SAM stand next to each other and stare ahead, both peek at the other at different moments and never at the same time.
15 For#2 | A | the same picture, closer; on "months" both look at the same time, for one blink.
16 Can | A | "moon": close SAM on the floor, pulls at the hoodie strings, looks down, then up at YOU, shy.
SECRET CAT: shot 12: only two yellow eyes in the left dark corner (cat sit at A+V(-3.6,0,-1.6), s .6)."""
P["E13-first"] = """Letters: F.letters(("SAMKN", 0), ("SAMKNE", T)) with T = F.w("inside") + .45 ; liftpanel lit="SAMKN" before T, "SAMKNE" after. Cabin light "moon", both sit on the floor (y -1.45). L = lobby(m,L) ground floor with Sam's own red door, H = the hall on YOUR floor lobby(m,H,False) sign "5".
1 I (start 0) | A | close SAM: cannot look at YOU, pulls the hood strings, head low.
2 I#2 | A | both: SAM lifts the head and looks at YOU; YOU does not understand yet, tilts the head.
3 First#2 | A | close YOU: squint, thinks, lips move "first floor". A question mark pops above the head.
4 Sam | L | "sunny": SAM comes out of the red front door with the sign SAM and FLOOR 1 (stands in front of it at L+V(6,0,-1.6)), locks it, waves at us. Stamp "FLOOR 1" (.3,.14).
5 Sam#2 | L | SAM walks the few steps to the open elevator (go to L+LS), turns to us, the doors close.
6 and | T | tower(m,t,T,fl) at V(450,0,0), view(T+V(0,15,0), 52): the red elevator shoots up from 0 to 1 until "UP" (whoosh), stops, chime.
7 Just | T | and comes all the way down again until "down#1" + .5, slower.
8 With | A | "sunny": a morning: YOU and SAM side by side, SAM smiles secretly to the side, YOU stares ahead.
9 Already | H | the doors on YOUR floor open (chime): SAM is ALREADY inside in the middle and waves: exactly like in part E03 shot 5 and 6 (camera view(H+V(0,2.9,-4), 9)). Stamp "ALREADY INSIDE" (.5,.13), red_arrow over SAM.
10 start at T-.2 | A | "moon": LETTER MOMENT: btn(5,A) lights up with E; it is the only bright thing.
SECRET CAT: shot 5, next to the plant L+V(-3.3,0,-2.2), s .7, watches SAM."""
P["E14-say"] = """Letters: F.letters(("SAMKNE", 0)) ; liftpanel lit="SAMKNE". The light is back: light "gold". Both stand.
1 So (start 0) | A | close YOU: deep breath, shoulders up, fists, determined.
2 Not | A | a bubble "FLOOR." pops above YOU; YOU pushes it away with one hand and it flies off to the left (move p), whoosh.
3 You#2 | A | YOU faces the left wall (stand A+V(-2.9,0,-.6), yaw -.9), a hand on the heart, talks to the wall: bubble with a small heart in it; SAM in the background on the right looks at YOU's back.
4 Then | A | YOU looks straight down (nod .5), talks to the shoes: camera low at the shoes looking up to the face: view(ME+V(0,1.3,0), 5.5, 8, -.6); bubble with a heart, tail down.
5 And | A | YOU turns around to SAM, slowly; both from the chest up, they look at each other.
6 It#3 | A | four tries, four quick poses in a row (new pose every .32 s): arms wide, one knee, hand on the heart, a bow. Stamps "TRY 1" "TRY 2" "TRY 3" "TRY 4" (.2,.18) one after the other, pop each.
7 and#2 | A | a huge heart bubble (bubble empty w 3, hh 2.2 with heart s 2.2 in front) between them; SAM's hands at the cheeks, smiles; hearts everywhere, chime.
8 And#3 | A | both side by side, hand in hand (grab the same point between them), turn to the doors (to us), happy, wait.
9 don't | A | same camera: the smiles stay but freeze; only the eyes blink; a long second. thump.
10 You#3 | A | YOU at the panel (stand A+V(1.9,0,-.7), yaw .6) pushes button after button with both hands (press=int(t*7)%7), SAM at the left.
11 You#4 | A | close on the little close button with a tiny red bow (two small red balls and a knot), YOUR hand punches it.
12 Maybe | A | SAM leans on the back wall, arms behind the back, looks at the ceiling, a bit too calm; YOU stops and turns the head to SAM slowly on "step".
SECRET CAT: shot 9, in the left back corner, also looks at us, wide eyes, s .6."""
P["E15-doors"] = """Letters: F.letters(("SAMKNE", 0)). L = lobby(m,L) ground floor, sign "1"; party(m,t,L,t0) is drawn in every lobby shot from "The" on. C = the crowd: lobby(m,C) at V(300,0,0) with party, the people stand in front of it and look at US.
1 Ding (start 0) | L | close on the sign above the doors: "3 1/2" jumps to "1" (ledsign via liftdoors sign=), chime; the doors start to move at "open".
2 doors | L | the doors slide open: YOU (L+LY) and SAM (L+LS) hand in hand inside, blink into the light, surprised.
3 And | C | the whole building: GUY[0], LADY[0], KID, BIGGUY, NANA, GUY[1], LADY[1] in a wide row at z 0..1.5, arms up, jumping (bob), confetti, cheer. Camera like YOUR view, slow move to the right.
4 Balloons | C | close on a bunch of balloons (n=9) that KID holds, one flies up.
5 A | C | NANA lifts the big cake (cake s 1.6) towards us, proud.
6 A#2 | C | BIGGUY with the trumpet at his mouth (trumpet with the mouthpiece at b.head+V(0,-.15,.5), R=rot(.5)), blows, notes, body shakes; on "reason" he looks at us and shrugs.
7 And#2 | C | the people step aside and GRAN walks forward through the middle with the notebook in her arm (go), stops in front.
8 Eleven | C | close GRAN: wags the finger, then laughs.
9 I | C | GRAN shows with both hands a tall tower in the air (hands go up); next to her RAY nods, hands on the hips.
10 Ray | C | RAY and GRAN side by side: he gives her the five dollars (fiver moves from his hand to hers on "pays"), she kisses it or waves it.
11 Nobody | C | RAY: tears of joy and a huge smile, throws the arms up, dances, people cheer behind him, confetti. Then YOU and SAM are seen in the elevator behind? No: end on RAY and GRAN hugging shoulder to shoulder.
SECRET CAT: shot 3, sits on the cake table C+V(5.8,1.35,-.6) next to the cake, s .6."""
P["E16-seven"] = """Letters: F.letters(("SAMKNE", 0), ("SAMKNEW", T)) with T = F.w("letter") ; liftpanel lit="SAMKNE" before T, "SAMKNEW" after. L = lobby(m,L) with party; A = cabin; F2 = a second cabin for the flashback (lit="", sign="4").
1 But (start 0) | L | YOU holds the open notebook (notebook s .42, both hands at its sides, done=6), SAM and GRAN left and right look over the shoulders; YOU points at the tape.
2 So | N | notebook very close on line 7: the tape comes off (peel 0 to 1 from "peel" to "tape" end), squeak. Keep the words covered by the camera angle? No: show them only from "And": hold peel at .04 until "off", then peel to 1 just at the end of this shot.
3 And | L | close YOU reads, lips move, eyes go along the line.
4 Step#2 | N | extreme close on line 7: "ACT SURPRISED" in red. On "Act" a thump and a small push in.
5 That's | N | the lines 5, 6 (neat, dark) and 7 (red, crooked): red_arrow at line 7; the yellow bar on 7. Stamp "NOT GRANDMA'S" (.5,.12) size .85.
6 You#3 | L | close YOU: looks at the page, at GRAN (left), then the head turns slowly to the right, to SAM. Silence.
7 Hi - .45 (absolute) | L | close SAM: caught, a red pen in the raised hand (thin red rod), shoulders up to the ears, tiny wave, embarrassed smile.
8 It#2 | B | flashback, light "gold": SAM and GRAN sit side by side behind the desk (SAM on RAY's chair) over the notebook, SAM writes with the red pen, GRAN nods; stamp "THREE WEEKS AGO"? No time was said: no stamp. 
9 Grandma | B | GRAN with wear=("chef","apron") behind a mountain of dumplings (boxstack and dumplings), throws one up and catches it. Stamp "CATERING" (.5,.13) on "catering", pop.
10 Sam#2 | B | light "candle": SAM alone at the desk late at night, head on the hand, draws, crumpled papers (white balls) all around; looks up at the screen where YOU stand.
11 the#3 | F2 | the first morning: YOU and SAM in the elevator, bubble "FLOOR." above YOU; SAM looks at YOU with hearts.
12 And#2 | A | LETTER MOMENT (empty cabin): btn(6,A) lights up with W at T, then all seven glow.
13 Read#2 | S | seven giant letter buttons S A M K N E W in a row (s 1.25, 1.75 apart) light up one after the other from "Read" to "order", a cue piano:60, 62, 64, 65, 67, 69, 71 for each. Do not write the answer anywhere.
14 Don't | L | YOU, SAM and GRAN look at us, all three a finger on the lips: shh.
15 Just | S | a giant phone (bigphone) with an empty message field (white box) and a blinking cursor; a finger types, dots appear.
SECRET CAT: shot 10, loaf on the desk corner B+V(2.7,1.35,-.1), s .6, asleep (sleepy)."""
P["E17-paw"] = """Letters: F.letters(("SAMKNEW", 0)) ; liftpanel lit="SAMKNEW" in A. L = lobby(m,L) with party. Q = a second cabin with lit="" that looks exactly like the first second of the film. The cat may speak here: cat(..., talk=True).
1 Oh (start 0) | L | YOU, SAM, GRAN and RAY cheer in the lobby; on "Oh" everybody stops and looks at us.
2 who | Q | close on the red STOP button, nobody there: view(stopbtn(Q)+V(-.1,.4,0), 3.3, -5, .1). On "button" a question mark above it.
3 Watch | S | a big old TV set or a film reel: stamp "0:01" (.5,.16) white, and arrows << made of boxes: rewind, whoosh.
4 first | Q | copy shot 1 of stories/E01-stuck/scene.py exactly (the_paw and its cameras), with its time shifted: use tt = t - F.w("first") in place of t for the movement, HIT = .3, and stop= for the button; cues thump and clang. It must look the same as the first second of the film. Let it play until "That's".
5 That's | L | close GRAN shows us both her hands, front side, shakes the head: not me.
6 That's#2 | Q | the paw lies on the STOP button; the camera follows the arm from the button down to the left and finds the whole CAT standing there on the floor at Q+V(1.9,0,-1.2), s .9 (paw() from her shoulder to the button), she looks at us, caught and proud.
7 Hi | Q | close on the cat's face, sitting, talk=True, she waves (wave=1). Chime.
8 Still | Q | even closer, smug, head tilts (turn), F.tag "STILL THE CAT".
9 I'm | four very short shots of .45 s, each a place with the cat in the middle: booth cupboard (B+V(-6.3,2.9,-3), view 6), roof (roof(m,R), sits at R+V(1.4,0,.2)), 1854 (expo, on the platform), the bridge (shakybridge, sits in the middle). pop on each cut.
10 See | Q | the cat sits below the panel, looks at us, talk=True, happy.
11 in#2 | Q | she turns her head to the button and lifts the paw (paw() to the STOP button), and on "one#2" + .25 she presses it: the same picture as the first second of the film (camera of shot 4), so the film loops. thump.
Here the cat is the star: big, clear, charming."""
for k, v in P.items(): open(f"/home/user/long/eng/stories/lists/{k}.md", "w").write(HEAD % k + v + "\n")
print(len(P), "lists")
