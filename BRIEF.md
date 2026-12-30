# Make one 3D cartoon Short. Everything is animated in code. No real people, no AI-generated pictures or clips.
Work only in this repository. Your number is N. You write ONE file: scenes/N.js. Never edit kit.js, render.mjs or other scenes.
Read first: kit.js (the 3D kit: cast, props, sets, camera), scenes/example.js (the pattern), voice/N.txt (every word with its start second), and your storyboard in story/N.md.

## Rules for the scene
- `export default { dur, sfx, build(S), tick(t,S) }`. dur is given in the storyboard. tick must set EVERYTHING from t alone (no stored state, no Math.random).
- What is on screen happens on the word that says it. Use the seconds in voice/N.txt.
- Frame is tall (9:16). At fov 38 you see about 0.39 x distance wide and 0.69 x distance tall. Two people side by side need distance 5 or more; keep them 0.8 to 1 apart. Look at chest or face height, not the floor. Someone's face must be big and clear in every shot.
- Captions cover the area from 62% to 82% of the height. Keep faces and key props above that.
- People stand on y=0 and face +z (to the camera). ry=90 faces +x (right), ry=-90 faces left. A walker must face the way it moves. pose angles: aL:[forward, out, elbow], lL:[forward, knee]. Arms: 90 forward = straight ahead, 180 = straight up. aL is on the +x side when facing the camera.
- P.hold(prop,'R') puts a prop in the hand; prop.rotation.x=1.57 makes it stand up when the arm points forward.
- Several places in one video: put each set in its own K.group, S.add them all, and set group.visible = K.on(t,a,b) in tick. Same for people: P.root.visible = K.on(t,a,b). At every moment exactly one set is visible.
- Something always moves: use idle/walk, kf, osc, slow camera moves (pos to pos2). Change shot every 1.2 to 3 seconds. Big poses, big faces: face names are calm happy grin shock sly angry sad focus proud sleep.
- First frame already shows the main person big, with the red arrow on them (arrow.userData.follow(t, person, 3.6)). No black or empty frame anywhere.
- Followable with the sound off: the pictures alone tell the story, and the last shot makes the twist obvious and holds to the end.
- sfx: [[second,'name'],...] names: tap step thud whoosh swish clank ding pop boing cheer gasp, and ['piano', Hz] as [t,'piano',Hz]. 10 to 25 of them, on the actions.

## Steps
1. Write scenes/N.js. Run `node render.mjs scenes/N.js --sheet 18`, then open out/N-sheet.jpg with Read and look at every frame. Fix what is wrong: people cut off, floating, through walls, facing the wrong way, faces hidden, empty frames, arrow missing. Zoom in on a part with `--sheet 12 --from 5 --to 9`. Repeat until every beat reads clearly (usually 3 to 6 rounds).
2. Final picture: `flock .lock node render.mjs scenes/N.js --video` with the Bash timeout at 600000. It makes out/N.mp4 with the sound effects in it. It waits its turn behind the other videos: that is normal, do not start it twice.
3. Everygen (load the tools with ToolSearch "select:mcp__Everygen__prepare_generation_input_upload,mcp__Everygen__complete_generation_input_upload,mcp__Everygen__open_edit,mcp__Everygen__add_to_edit,mcp__Everygen__caption_edit,mcp__Everygen__restyle_edit_captions,mcp__Everygen__edit_timeline,mcp__Everygen__view_edit_frame,mcp__Everygen__export_edit,mcp__Everygen__get_edit_render"):
   a. Upload out/N.mp4 (kind referenceVideo, curl true), run the curl it gives, then complete it.
   b. open_edit with that video, aspectRatio "9:16". add_to_edit the voice (text in voice/N.json; the recordings are kept in Everygen, not in this repository) with role "voice" at second 0. The voice is already made: do not make another.
   c. The video's own sound is only quiet effects. Set it to volume 0.6.
   d. caption_edit style "faceless-challenge", size "large", overrides {"yPercent":72}. Then compare the caption words with the text in voice/N.json and fix any wrong word.
   e. view_edit_frame at 1, 8, 16 and the last second. Then export_edit once, and get_edit_render with waitSeconds 110 until it is ready.
   f. Download the finished file with curl to out/N-final.mp4.
   If Everygen says it is busy, wait and try the same step again. Never start over. Use no tool that generates pictures or video.
4. Watch it: `ffmpeg -v error -y -i out/N-final.mp4 -vf "fps=2,scale=200:-1,tile=10x6" -frames:v 1 out/N-check.jpg` and Read that picture.
## Send back (short)
Path of the final file, its length, the Everygen project id and video address, credits used, and anything you know is off. Then stop.
