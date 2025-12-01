#!/usr/bin/env sh

. venv/bin/activate
cd src
export PYTHONPATH=$(pwd):$PYTHONPATH
python advent2025 $1 $2
