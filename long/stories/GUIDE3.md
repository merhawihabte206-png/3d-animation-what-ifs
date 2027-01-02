# Vertical Shorts (9:16): what is different from GUIDE2.md
Parts that start with V are drawn 1080 wide and 1920 high. Everything else in GUIDE2.md stays true (traps, people, animals, props, lights, taste).
- Your Short re-uses a finished scene: copy its places, people and acting from the scene.py named in your list. Write NEW cameras, closer and taller. Word times are different: run `python3 words.py <part>`.
- Picture size: visible height = .65*dist, visible WIDTH = only .36*dist. One face: dist 6. One person to the waist: 7.5. Whole person or sitting dog: 9. Two people side by side: stand them at most 1.7 apart, dist 9 to 10. Better: one in front low, the other behind and higher.
- Aim the camera point a little BELOW the face, so that faces sit between 15% and 60% of the height. Captions sit at 70%. Below 80% the app covers the picture: nothing important there. Top 8%: empty.
- First picture (second 0) must already show the main character big, moving, with a strong face. No slow start.
- A shot lasts 0.7 to 2.5 seconds. Every cut changes size or angle. Push in on nearly every shot.
- Last shot ends looking like the first shot (same place, same size), because the Short plays in a loop.
- No counter, no name tags. One big stamp only in the first 2.5 seconds, as in your list: F.stamp(0, 2.5, "TEXT", "#ffd21f", (.5, .14), .62). At most 14 letters a line.
- Draw with `./see.sh <part>` and open every picture file. 3 or 4 rounds. Look for: a face cut off at the left or right edge, a face behind the caption, a hand not touching what it holds, floating people, tiny people.
- Files: only `stories/<part>/scene.py`. F = MFilm("<part>"), last line scene = F.scene(world).
When right, reply with one line: part, number of shots, done. Do not render video.

## Sitting or kneeling on the floor
Put the feet BELOW the floor, y = -1.45 to sit and y = -.9 to kneel: the floor hides the legs and the body rests on the ground. Never seat= without something to sit on.
expr "blink" (> <) reads as pain or shock: never use it for laughing or happy people, use "smile" with bob and a tilted head.
