#!/bin/bash
# Uso: screenshot.sh [area]   (sin argumento captura todo)
DIR="$HOME/Images/Screenshots"
mkdir -p "$DIR"
ARCHIVO="$DIR/$(date +'%Y-%m-%d_%H-%M-%S').png"

if [ "$1" = "area" ]; then
  REGION=$(slurp) || exit 0   # Cancelado con Esc: no guardar nada
  grim -g "$REGION" "$ARCHIVO" || exit 1
  MENSAJE="✂️ Área Capturada"
else
  grim "$ARCHIVO" || exit 1
  MENSAJE="📸 Captura Guardada"
fi

wl-copy --type image/png <"$ARCHIVO"
notify-send "$MENSAJE" "$ARCHIVO"
