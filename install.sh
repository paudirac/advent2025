#!/usr/bin/env sh

if [ ! -L venv ]; then
    python -m venv venv
fi

. venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r src/requirements.txt
