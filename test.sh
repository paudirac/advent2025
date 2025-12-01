#!/usr/bin/env sh

. venv/bin/activate
cd src
export PYTHONPATH=$(pwd):$PYTHONPATH
pytest-watch
