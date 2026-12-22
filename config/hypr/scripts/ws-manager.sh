#!/bin/bash
# Workspaces separados por monitor: laptop 1-10, HDMI 11-20.
# Uso: ws-manager.sh workspace|movetoworkspace <1-10>
ACCION=$1
WS=$2

[[ "$WS" =~ ^[0-9]+$ ]] || { echo "Workspace inválido: $WS" >&2; exit 1; }

MONITOR=$(hyprctl activeworkspace -j | jq -r .monitor)

if [ "$MONITOR" = "HDMI-A-1" ]; then
  TARGET=$((WS + 10))
else
  TARGET=$WS
fi

# Con config en Lua, hyprctl dispatch recibe expresiones Lua
case "$ACCION" in
  workspace) hyprctl dispatch "hl.dsp.focus({ workspace = $TARGET })" ;;
  movetoworkspace) hyprctl dispatch "hl.dsp.window.move({ workspace = $TARGET })" ;;
  *) echo "Acción inválida: $ACCION" >&2; exit 1 ;;
esac
