#!/bin/bash
# Alterna el modo juego: quita blur, sombras, gaps y bordes redondeados.
if [ "$(hyprctl getoption decoration:blur:enabled -j | jq -r .bool)" = "false" ]; then
  hyprctl reload
  notify-send "🎮 Modo juego desactivado"
else
  hyprctl eval 'hl.config({ general = { gaps_in = 0, gaps_out = 0 }, decoration = { rounding = 0, active_opacity = 1, inactive_opacity = 1, shadow = { enabled = false }, blur = { enabled = false } } })'
  notify-send "🎮 Modo juego activado"
fi
