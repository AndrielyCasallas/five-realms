#!/bin/bash
# Textos de la pantalla de bloqueo. Uso: lock-info.sh fecha|bateria
case "$1" in
  fecha)
    dias=(domingo lunes martes miércoles jueves viernes sábado)
    meses=(enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre)
    read -r w d m < <(date '+%w %-d %-m')
    echo "${dias[w]}, $d de ${meses[m - 1]}"
    ;;
  bateria)
    for b in /sys/class/power_supply/BAT*; do
      [ -r "$b/capacity" ] || exit 0
      [ "$(<"$b/status")" = "Charging" ] && txt="Cargando" || txt="Batería"
      echo "$txt $(<"$b/capacity")%"
      exit 0
    done
    ;;
esac
