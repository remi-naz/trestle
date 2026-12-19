#!/bin/sh
# Runs one Trestle hook. Without python3 it does nothing, so the hooks stay
# optional: Trestle's skills enforce the same rules on their own.
command -v python3 >/dev/null 2>&1 || exit 0
exec python3 "$(dirname "$0")/trestle_hooks.py" "$@"
