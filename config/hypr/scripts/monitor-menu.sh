#!/bin/bash
# Menú de pantallas (SUPER + L). Guarda la elección en monitors_config.lua,
# así que se conserva al reiniciar.

CONF="$HOME/.config/hypr/monitors_config.lua"
LAPTOP_MODE="1920x1080@60"
HDMI_MODE="1680x1050@60"

# transform: 0 = normal, 1 = 90°, 2 = 180°, 3 = 270°
laptop() { # $1 = transform
  echo "hl.monitor({ output = \"eDP-1\", mode = \"$LAPTOP_MODE\", position = \"0x0\", scale = \"1\", transform = $1 })"
}
hdmi() { # $1 = transform
  echo "hl.monitor({ output = \"HDMI-A-1\", mode = \"$HDMI_MODE\", position = \"auto\", scale = \"1\", transform = $1 })"
}

opciones="1. Extendido
2. Espejo (Mirror)
3. Solo Laptop
4. HDMI vertical (90°)
5. HDMI vertical (270°)
6. Ambas verticales (90°)"

eleccion=$(wofi --dmenu --prompt "Pantallas:" --lines 7 --width 340 <<<"$opciones")

case "$eleccion" in
  "") exit 0 ;;
  1.*) nueva="$(laptop 0; hdmi 0)" ;;
  2.*)
    # HDMI a 1920x1080 para que sea un clon exacto, sin estiramientos
    nueva="$(laptop 0
      echo 'hl.monitor({ output = "HDMI-A-1", mode = "1920x1080@60", position = "auto", scale = "1", mirror = "eDP-1" })')" ;;
  3.*)
    nueva="$(laptop 0
      echo 'hl.monitor({ output = "HDMI-A-1", disabled = true })')" ;;
  4.*) nueva="$(laptop 0; hdmi 1)" ;;
  5.*) nueva="$(laptop 0; hdmi 3)" ;;
  6.*) nueva="$(laptop 1; hdmi 1)" ;;
  *) exit 1 ;;
esac

printf '%s\n' "$nueva" >"$CONF"
hyprctl reload
