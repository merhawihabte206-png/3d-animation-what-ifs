# Shot list for E17-paw
Format: number, the word the shot starts on (word#n as printed by words.py) | where | what happens. Draw every shot; you may split a long one in two, never drop one.
A = the cabin, B = booth (grandma's room), L = lobby or hall, N = notebook page in a studio, S = a studio.
Letters: F.letters(("SAMKNEW", 0)) ; liftpanel lit="SAMKNEW" in A. L = lobby(m,L) with party. Q = a second cabin with lit="" that looks exactly like the first second of the film. The cat may speak here: cat(..., talk=True).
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
Here the cat is the star: big, clear, charming.
