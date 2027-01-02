#!/bin/bash
# Sets the films up in ./engine: the animation engine (github.com/nocodehack/animation-engine, Apache 2.0)
# at one fixed commit, our small changes to it, and our kit and stories.
set -e
cd "$(dirname "$0")"
C=6f317821e63c1afcaac873d3973aebe5cab3b87d
curl -sSfL -o engine.tgz "https://codeload.github.com/nocodehack/animation-engine/tar.gz/$C"
mkdir -p engine && tar xzf engine.tgz -C engine --strip-components=1 && rm engine.tgz
(cd engine && patch -p1 < ../engine-changes.patch && python3 -m venv .venv && .venv/bin/python -m pip install -q -r requirements.txt)
mkdir -p engine/stories && cp -r kit.py BRIEF.md stories/* engine/stories/ && cp render.py look.py splice.py still.sh engine/
echo "Ready. Add voice.mp3 to each story folder, then from ./engine: .venv/bin/python render.py the-mop 4"
