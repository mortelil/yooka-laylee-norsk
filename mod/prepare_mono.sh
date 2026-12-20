#!/bin/sh
# Provide MonoMod's expected library name using the game's existing Mono.
set -eu
base=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd -P)
target=../../YookaLaylee_Data/Mono/x86_64/libmono.so
link="$base/libmonosgen-2.0.so"
if [ ! -f "$base/$target" ]; then
    echo 'Fant ikke Mono-biblioteket til native Yooka-Laylee.' >&2
    exit 1
fi
if [ -L "$link" ]; then
    if [ "$(readlink "$link")" != "$target" ]; then
        echo 'En annen Mono-lenke finnes allerede. Ingen filer er endret.' >&2
        exit 1
    fi
elif [ -e "$link" ]; then
    echo 'En fremmed fil blokkerer Mono-oppsettet. Ingen filer er endret.' >&2
    exit 1
else
    ln -s "$target" "$link"
fi
