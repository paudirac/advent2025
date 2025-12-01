#!/usr/bin/env sh

. venv/bin/activate
export PYTHONPATH=$(pwd)/src:$PYTHONPATH

DIR="$(pwd)"
emacs --eval "(progn
  (find-file \"$DIR/src/advent2025/__main__.py\")
  (lsp-deferred))" &
