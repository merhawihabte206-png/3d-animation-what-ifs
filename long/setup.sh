#!/bin/bash
# Sets the long films up in ./engine: the animation engine (github.com/nocodehack/animation-engine, Apache 2.0) at one fixed commit, our changes, kits and stories.
set -e
cd "$(dirname "$0")"
C=6f317821e63c1afcaac873d3973aebe5cab3b87d
curl -sSfL -o engine.tgz "https://codeload.github.com/nocodehack/animation-engine/tar.gz/$C"
mkdir -p engine && tar xzf engine.tgz -C engine --strip-components=1 && rm engine.tgz
(cd engine && patch -p1 < ../engine-changes.patch && python3 -m venv .venv && .venv/bin/python -m pip install -q -r requirements.txt)
cp fonts/*.ttf engine/engine/fonts/
mkdir -p engine/stories && cp -r stories/* engine/stories/ && cp *.py see.sh join.sh watch.sh engine/ && cp -r q engine/
echo "Ready. Add voice.wav to each story folder, then from ./engine: .venv/bin/python rend.py 3 01-pick"
