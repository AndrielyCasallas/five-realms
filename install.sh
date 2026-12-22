#!/usr/bin/env bash
# ╔════════════════════════════════════════════════════════════════╗
# ║  dotfiles — instalador completo                                ║
# ║  Hyprland · Waybar · Kitty · Rofi · Fastfetch · Zsh · temas    ║
# ╚════════════════════════════════════════════════════════════════╝
#
#  ./install.sh                 instala todo con enlaces simbólicos (recomendado)
#  ./install.sh --deps          instala paquetes del escritorio (packages/base.txt)
#  ./install.sh --deps dev      … de desarrollo: Go, Java, Angular, Python, R, VS Code…
#  ./install.sh --deps all      base + dev + apps (Spotify, Discord, Obsidian…)
#  ./install.sh --copy          copia los archivos en vez de enlazarlos
#  ./install.sh --theme seraph  tema inicial (alucard | seraph | verdant | solaris | tokyo)
#  ./install.sh --only "kitty waybar themes"   sólo esos componentes
#  ./install.sh --dry-run       muestra qué haría, sin tocar nada
#  ./install.sh --wallpapers    regenera los fondos generados por script
#  ./install.sh --uninstall     quita los enlaces y restaura el último backup
#  ./install.sh --list          lista los componentes disponibles
#
#  Todo lo que se reemplaza se guarda antes en ~/.dotfiles-backup/<fecha>/
set -euo pipefail

DOTFILES="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
CONFIG_DIR="${XDG_CONFIG_HOME:-$HOME/.config}"
BIN_DIR="$HOME/.local/bin"
APPS_DIR="$HOME/.local/share/applications"
BACKUP_ROOT="$HOME/.dotfiles-backup"
BACKUP_DIR="$BACKUP_ROOT/$(date +%Y%m%d-%H%M%S)"

MODE="link"; DEPS=0; DEP_SETS="base"; DRY=0; THEME="alucard"; ONLY=""; ACTION="install"; REGEN=0

# ── colores ─────────────────────────────────────────────────────
if [[ -t 1 ]]; then
    R=$'\e[38;2;255;26;60m'; P=$'\e[38;2;165;143;214m'; G=$'\e[38;2;207;181;122m'
    D=$'\e[2m'; B=$'\e[1m'; N=$'\e[0m'
else R=""; P=""; G=""; D=""; B=""; N=""; fi
info() { printf '%s›%s %s\n' "$P" "$N" "$*"; }
ok()   { printf '%s✔%s %s\n' "$G" "$N" "$*"; }
warn() { printf '%s!%s %s\n' "$R" "$N" "$*" >&2; }
die()  { warn "$*"; exit 1; }
run()  { if (( DRY )); then printf '%s  [dry-run] %s%s\n' "$D" "$*" "$N"; else "$@"; fi; }

banner() {
    printf '%s' "$P"
    cat <<'EOF'
       ·  ✧  ·   d o t f i l e s   ·  ✧  ·
   ───────────────────────────────────────────
EOF
    printf '%s' "$N"
}

usage() { awk '/^#  \.\/install.sh/,/^#  Todo lo/' "$0" | sed 's/^#  \{0,1\}//'; }

# ── componentes ─────────────────────────────────────────────────
# config/<x>  → ~/.config/<x>
config_components() { find "$DOTFILES/config" -mindepth 1 -maxdepth 1 -printf '%f\n' | sort; }
all_components() { config_components; echo shell; echo bin; echo apps; }

wanted() {  # ¿el componente $1 está seleccionado?
    [[ -z "$ONLY" ]] && return 0
    [[ " $ONLY " == *" $1 "* ]]
}

# ── backup + enlace/copia ───────────────────────────────────────
backup() {
    local target="$1"
    [[ -e "$target" || -L "$target" ]] || return 0
    # si ya es un enlace a este repo, no hace falta backup
    if [[ -L "$target" && "$(readlink -f "$target")" == "$DOTFILES"* ]]; then
        run rm -f "$target"; return 0
    fi
    local rel="${target#"$HOME"/}"
    run mkdir -p "$BACKUP_DIR/$(dirname "$rel")"
    run mv "$target" "$BACKUP_DIR/$rel"
    (( DRY )) || echo "$rel" >> "$BACKUP_DIR/MANIFEST"
    info "${D}backup:${N} ~/$rel"
}

place() {  # place <origen> <destino>
    local src="$1" dst="$2"
    run mkdir -p "$(dirname "$dst")"
    backup "$dst"
    if [[ "$MODE" == "link" ]]; then
        run ln -s "$src" "$dst"
    else
        run cp -a "$src" "$dst"
    fi
    ok "${dst/#$HOME/\~}"
}

# ── dependencias ────────────────────────────────────────────────
read_list() { sed -E 's/#.*//; s/[[:space:]]+$//; /^[[:space:]]*$/d' "$1"; }

install_pkgs() {  # install_pkgs <archivo>
    command -v pacman >/dev/null || die "Sólo se soporta Arch (pacman) para --deps."
    mapfile -t pkgs < <(read_list "$1")
    local missing=() repo=() aur=()
    for p in "${pkgs[@]}"; do pacman -Qq "$p" >/dev/null 2>&1 || missing+=("$p"); done
    if (( ${#missing[@]} == 0 )); then ok "$(basename "$1"): todo instalado (${#pkgs[@]} paquetes)"; return; fi
    info "$(basename "$1"): faltan ${#missing[@]} → ${missing[*]}"
    for p in "${missing[@]}"; do
        if pacman -Si "$p" >/dev/null 2>&1; then repo+=("$p"); else aur+=("$p"); fi
    done
    (( ${#repo[@]} )) && run sudo pacman -S --needed "${repo[@]}"
    if (( ${#aur[@]} )); then
        local helper=""
        command -v yay >/dev/null && helper=yay || { command -v paru >/dev/null && helper=paru; }
        if [[ -n "$helper" ]]; then run "$helper" -S --needed "${aur[@]}"
        else warn "Instala desde AUR a mano (no hay yay/paru): ${aur[*]}"; fi
    fi
}

install_npm_globals() {
    command -v npm >/dev/null || { warn "npm no está instalado, salto los globales"; return; }
    mapfile -t pkgs < <(read_list "$DOTFILES/packages/npm-global.txt")
    for p in "${pkgs[@]}"; do
        if npm ls -g --prefix "$HOME/.local" "$p" >/dev/null 2>&1; then ok "npm: $p ya instalado"
        else run npm install -g --prefix "$HOME/.local" "$p" && ok "npm: $p"; fi
    done
}

install_vscode_exts() {
    local code_bin; code_bin="$(command -v code || command -v codium || true)"
    [[ -n "$code_bin" ]] || { warn "VS Code no está instalado, salto las extensiones"; return; }
    local have; have="$("$code_bin" --list-extensions 2>/dev/null | tr 'A-Z' 'a-z')"
    mapfile -t exts < <(read_list "$DOTFILES/packages/vscode-extensions.txt")
    local n=0
    for e in "${exts[@]}"; do
        grep -qx "${e,,}" <<<"$have" && continue
        run "$code_bin" --install-extension "$e" --force >/dev/null && ok "vscode: $e"; n=$((n+1))
    done
    if (( n == 0 )); then ok "vscode: las ${#exts[@]} extensiones ya están instaladas"; fi
}

install_deps() {
    local sets="$DEP_SETS"; [[ "$sets" == "all" ]] && sets="base dev apps"
    for set in ${sets//,/ }; do
        local f="$DOTFILES/packages/$set.txt"
        [[ -f "$f" ]] || die "No existe packages/$set.txt (usa: base, dev, apps, all)"
        install_pkgs "$f"
        if [[ "$set" == "dev" ]]; then
            install_npm_globals
            install_vscode_exts
            if command -v docker >/dev/null && ! id -nG | grep -qw docker; then
                info "Tip Docker: ${B}sudo systemctl enable --now docker && sudo usermod -aG docker \$USER${N}"
            fi
        fi
    done
}

# ── instalar ────────────────────────────────────────────────────
do_install() {
    banner
    info "Repo:  ${B}$DOTFILES${N}"
    info "Modo:  ${B}$MODE${N}   Tema: ${B}$THEME${N}   ${ONLY:+Sólo: ${B}$ONLY${N}}"
    (( DRY )) && warn "dry-run: no se modificará nada"
    echo

    (( DEPS )) && { printf '%s── paquetes ──%s\n' "$G" "$N"; install_deps; echo; }

    printf '%s── ~/.config ──%s\n' "$G" "$N"
    while read -r c; do
        wanted "$c" || continue
        place "$DOTFILES/config/$c" "$CONFIG_DIR/$c"
    done < <(config_components)

    # fastfetch lo gestiona theme-switch (enlaza config.jsonc al tema activo)
    if wanted themes && [[ -f "$CONFIG_DIR/fastfetch/config.jsonc" && ! -L "$CONFIG_DIR/fastfetch/config.jsonc" ]]; then
        backup "$CONFIG_DIR/fastfetch/config.jsonc"
    fi

    if wanted shell; then
        echo; printf '%s── shell ──%s\n' "$G" "$N"
        for f in "$DOTFILES"/home/.[!.]*; do place "$f" "$HOME/$(basename "$f")"; done
    fi

    if wanted bin; then
        echo; printf '%s── ~/.local/bin ──%s\n' "$G" "$N"
        for f in "$DOTFILES"/bin/*; do place "$f" "$BIN_DIR/$(basename "$f")"; done
        [[ ":$PATH:" == *":$BIN_DIR:"* ]] || warn "~/.local/bin no está en tu PATH"
    fi

    if wanted apps; then
        echo; printf '%s── lanzadores (rofi) ──%s\n' "$G" "$N"
        run mkdir -p "$APPS_DIR"
        for f in "$DOTFILES"/applications/*.desktop; do
            if (( DRY )); then run "sed @HOME@ → $HOME > $APPS_DIR/$(basename "$f")"
            else sed "s#@HOME@#$HOME#g" "$f" > "$APPS_DIR/$(basename "$f")"; fi
            ok "${APPS_DIR/#$HOME/\~}/$(basename "$f")"
        done
    fi

    (( REGEN )) && regen_wallpapers

    if wanted themes || wanted bin; then
        echo; printf '%s── tema ──%s\n' "$G" "$N"
        if (( DRY )); then run "$BIN_DIR/theme-switch $THEME"
        elif [[ -n "${HYPRLAND_INSTANCE_SIGNATURE:-}" ]]; then "$BIN_DIR/theme-switch" "$THEME"
        else
            ln -sfn "$CONFIG_DIR/themes/$THEME" "$CONFIG_DIR/themes/current"
            mkdir -p "$CONFIG_DIR/fastfetch"
            ln -sfn "$CONFIG_DIR/themes/current/fastfetch.jsonc" "$CONFIG_DIR/fastfetch/config.jsonc"
            ok "Tema '$THEME' preparado (se aplicará al iniciar Hyprland)"
        fi
    fi

    echo
    [[ -d "$BACKUP_DIR" ]] && info "Backup guardado en ${B}${BACKUP_DIR/#$HOME/\~}${N}"
    [[ "$(basename "${SHELL:-}")" != "zsh" ]] && info "Tip: usa zsh como shell →  ${B}chsh -s \$(which zsh)${N}"
    ok "${B}Listo.${N} Cambia de tema con ${B}Super+T${N}, el botón 󰏘 de waybar o ${B}theme-switch${N}."
}

# ── desinstalar ─────────────────────────────────────────────────
do_uninstall() {
    banner
    local last
    last="$(find "$BACKUP_ROOT" -mindepth 1 -maxdepth 1 -type d 2>/dev/null | sort | tail -1 || true)"
    info "Quitando enlaces que apuntan a $DOTFILES"
    local ff="$CONFIG_DIR/fastfetch/config.jsonc"
    [[ -L "$ff" && "$(readlink "$ff")" == *themes/current* ]] && { run rm -f "$ff"; ok "quitado ${ff/#$HOME/\~}"; }
    while IFS= read -r -d '' l; do
        [[ "$(readlink -f "$l")" == "$DOTFILES"* ]] && { run rm -f "$l"; ok "quitado ${l/#$HOME/\~}"; }
    done < <(find "$CONFIG_DIR" "$HOME" "$BIN_DIR" -maxdepth 2 -type l -print0 2>/dev/null)
    if [[ -n "$last" && -f "$last/MANIFEST" ]]; then
        info "Restaurando backup ${last/#$HOME/\~}"
        while IFS= read -r rel; do
            dest="$HOME/$rel"
            [[ -e "$dest" || -L "$dest" ]] && { warn "existe, no lo piso: ~/$rel"; continue; }
            run mkdir -p "$(dirname "$dest")"
            run cp -a "$last/$rel" "$dest"
            ok "restaurado ~/$rel"
        done < "$last/MANIFEST"
    else
        warn "No hay backups en $BACKUP_ROOT"
    fi
}

regen_wallpapers() {
    echo; printf '%s── fondos ──%s\n' "$G" "$N"
    python3 -c 'import PIL' 2>/dev/null || die "Necesitas python-pillow para --wallpapers"
    for g in "$DOTFILES"/tools/wallpapers/gen_*.py; do
        local t; t="$(basename "$g" .py)"; t="${t#gen_}"
        [[ -d "$DOTFILES/config/themes/$t" ]] && run python3 -I "$g" "$DOTFILES/config/themes/$t/wallpaper.png"
    done
}

# ── argumentos ──────────────────────────────────────────────────
while (( $# )); do
    case "$1" in
        -d|--deps)        DEPS=1
                          if [[ "${2:-}" =~ ^(base|dev|apps|all)(,(base|dev|apps|all))*$ ]]; then DEP_SETS="$2"; shift; fi ;;
        -c|--copy)        MODE="copy" ;;
        -t|--theme)       THEME="${2:?falta el nombre del tema}"; shift ;;
        -o|--only)        ONLY="${2:?falta la lista}"; shift ;;
        -n|--dry-run)     DRY=1 ;;
        -w|--wallpapers)  REGEN=1 ;;
        -u|--uninstall)   ACTION="uninstall" ;;
        -l|--list)        ACTION="list" ;;
        -h|--help)        usage; exit 0 ;;
        *)                warn "Opción desconocida: $1"; usage; exit 1 ;;
    esac
    shift
done

[[ -d "$DOTFILES/config/themes/$THEME" ]] || die "No existe el tema '$THEME' (hay: $(ls "$DOTFILES/config/themes" | grep -v current | xargs))"

case "$ACTION" in
    install)   do_install ;;
    uninstall) do_uninstall ;;
    list)      all_components ;;
esac
