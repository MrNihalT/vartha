#!/bin/zsh
cd "${0:A:h}" || exit 1
umask 077
echo "Loading the Malayalam and English models on this Mac…"
exec .cache/bilingual/bin/python tools/live-test/server.py
