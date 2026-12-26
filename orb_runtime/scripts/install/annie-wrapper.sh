#!/usr/bin/env bash
# annie-wrapper.sh — symlinked to ~/.local/bin/annie.
# Activates the managed venv and execs the real annie CLI.

OPENJARVIS_HOME="${OPENJARVIS_HOME:-$HOME/.openjarvis}"
VENV="$OPENJARVIS_HOME/.venv"

if [[ ! -d "$VENV" ]]; then
    echo "annie: venv not found at $VENV" >&2
    echo "Re-run the installer: curl -fsSL https://codeWithNitish01.github.io/OpenAnnie/install.sh | bash" >&2
    exit 1
fi

exec "$VENV/bin/annie" "$@"
