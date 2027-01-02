#!/bin/bash
# save.sh "message": copies the long-film code and texts (no voices, videos, links or ids) into the repository, commits and pushes to main
set -e; R=/home/user/3d-animation-what-ifs; L=/home/user/long/eng; D=$R/long; mkdir -p $D/fonts $D/stories/lists $D/scripts $D/publish $D/q
cp $L/{rend,rev,see,words,overlay,soundtrack,modern_music,thumb,thumb2}.py $L/{see,join,watch}.sh $D/; cp $L/q/pool.sh $D/q/
cp $L/stories/*.py $L/stories/GUIDE*.md $D/stories/; cp $L/stories/lists/*.md $D/stories/lists/
for d in $L/stories/*/; do n=$(basename $d); if [ -f $d/words.json ] && [ -f $d/scene.py ]; then mkdir -p $D/stories/$n; cp $d/scene.py $d/words.json $D/stories/$n/; fi; done
cp /home/user/long/publish/*.md $D/publish/; cp /home/user/long/save.sh /home/user/long/engine-changes.patch /home/user/long/setup.sh $D/
for f in lang lift; do cp /home/user/$f/script.py $D/scripts/$f-script.py; cp /home/user/$f/facts.md $D/scripts/$f-facts.md; done; cp /home/user/lift/lists.py $D/scripts/lift-lists.py
for f in Anton BlackHanSans-Regular Lalezar-Regular ZCOOLKuaiLe-Regular; do cp $L/engine/fonts/$f.ttf $D/fonts/; done   # open fonts (SIL OFL)
cd $R; git add long README.md; if git diff --cached -- . ':!long/save.sh' | grep -E "^\+" | grep -qE "X-Goog|Signature=|xi-api|sk_[a-z0-9]{10}|BEGIN .*KEY|@gmail|storage.googleapis"; then echo "STOP: something private"; git reset -q; exit 1; fi
git diff --cached --quiet && { echo "nothing new"; exit 0; }
git commit -qm "$1

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01KsPFae4hUHePiorva7JCch"; git push -q origin main; git log --oneline | head -1; git status -sb | head -1
