# 🚀 PROMPT (Elige SOLO UNO: Starship o P10k)
# Si usas Powerlevel10k, deja la línea de ZSH_THEME arriba.
# Si prefieres Starship, deja esta:
eval "$(starship init zsh)"

# 📂 ALIASES PRO
alias ls='lsd --group-dirs first'
alias la='lsd -a'
alias lla='lsd -la'
alias lt='lsd --tree'
alias cat='bat --theme="base16" --style="plain"'
alias teams='teams-for-linux --enable-features=UseOzonePlatform --ozone-platform=wayland'
alias hyprland-edit-config="nvim ~/.config/hypr/hyprland.conf"
alias connect-onpremise="ssh root@100.70.165.10"
#IA_LOCAL
alias ia-on='pgrep -x ollama > /dev/null || (ollama serve > /dev/null 2>&1 & sleep 2); \
    if [ -f ~/Modelfile ]; then \
        echo "Actualizando andriely-ia..."; \
        ollama create andriely-ia -f ~/Modelfile > /dev/null; \
    fi; \
    notify-send "IA ON" "Andriely-IA está lista" -i face-smile; \
    ollama run andriely-ia'

alias ia-off='sudo pkill -9 ollama && pkill -9 -f "ollama runner" && notify-send "IA OFF" "RAM liberada" -i face-cool'
alias office='flatpak run org.onlyoffice.desktopeditors'
alias ll='eza -l --icons --group-directories-first'
alias ls='eza --icons'
alias "open-vault-engineering"='cd ~/Proyects/Personal/Peyux-Engineering-Vault && nvim .'
alias "new-password"='~/Proyects/Scripts/securePasswords/init.sh'
alias "tf"="terraform"
alias "mysql-onoff"="$HOME/Proyects/Scripts/on-off-mysql/init.sh"


# Función para compilar C++ rápido
gcp() {
    # Verificamos que pases un argumento
    if [[ -z "$1" ]]; then
        echo "❌ Uso: gcp archivo.cpp"
        return 1
    fi

    # Definimos el nombre de salida basado en el archivo
    local output="${1%.*}_compiled"

    # Compilamos
    g++ "$1" -o "$output" && echo "✅ Compilado: $output"
}

topic() {
    local target_dir="$HOME/Proyects/Personal/Peyux-Engineering-Vault/$1"
    mkdir -p "$target_dir" && cd "$target_dir"
    
    # Si el archivo no existe, crea uno con estructura básica
    if [[ ! -f "main.cpp" ]]; then
        echo -e "#include <iostream>\nusing namespace std;\nint main() {\n    std::cout << \"Tema: $1\" << std::endl;\n    return 0;\n}" > main.cpp
    fi
    
    nvim main.cpp
}
# 🛠️ DESARROLLO (Flutter & Android)
export FLUTTER_HOME="$HOME/flutter"
export ANDROID_HOME=/opt/android-sdk
export CHROME_EXECUTABLE=/usr/bin/chromium
export PATH="$FLUTTER_HOME/bin:$ANDROID_HOME/platform-tools:$HOME/.local/bin:$PATH"

# 🎨 PLUGINS (Rutas típicas de Arch/Hyprland)
[[ -f /usr/share/zsh/plugins/zsh-syntax-highlighting/zsh-syntax-highlighting.zsh ]] && source /usr/share/zsh/plugins/zsh-syntax-highlighting/zsh-syntax-highlighting.zsh
[[ -f /usr/share/zsh/plugins/zsh-autosuggestions/zsh-autosuggestions.zsh ]] && source /usr/share/zsh/plugins/zsh-autosuggestions/zsh-autosuggestions.zsh

# 🌍 LENGUAJE
export LANG=en_US.UTF-8

# ✨ BIENVENIDA (Esto se ejecuta al final para que no retrase la carga)
clear
echo "¡Hola de nuevo, Andriely! Todo listo en tu Lenovo."
echo "---------------------------------------------------"
fastfetch



# --- ⌨️ NAVEGACIÓN PROFESIONAL ---

# Crear un array asociativo para las teclas
typeset -g -A key

key[Home]="${terminfo[khome]}"
key[End]="${terminfo[kend]}"
key[Insert]="${terminfo[kich1]}"
key[Backspace]="${terminfo[kbs]}"
key[Delete]="${terminfo[kdch1]}"
key[Up]="${terminfo[kcuu1]}"
key[Down]="${terminfo[kcud1]}"
key[Left]="${terminfo[kcub1]}"
key[Right]="${terminfo[kcuf1]}"
key[PageUp]="${terminfo[kpp]}"
key[PageDown]="${terminfo[knp]}"

# Configurar los binds usando el array
[[ -n "${key[Home]}" ]]     && bindkey -- "${key[Home]}"     beginning-of-line
[[ -n "${key[End]}" ]]      && bindkey -- "${key[End]}"      end-of-line
[[ -n "${key[Insert]}" ]]   && bindkey -- "${key[Insert]}"   overwrite-mode
[[ -n "${key[Delete]}" ]]   && bindkey -- "${key[Delete]}"   delete-char
[[ -n "${key[PageUp]}" ]]   && bindkey -- "${key[PageUp]}"   beginning-of-buffer-or-history
[[ -n "${key[PageDown]}" ]] && bindkey -- "${key[PageDown]}" end-of-buffer-or-history

# Control + Flechas (Para saltar palabras)
# Estos códigos son específicos de Kitty/Xterm
bindkey '^[[1;5C' forward-word       # Ctrl+Derecha
bindkey '^[[1;5D' backward-word      # Ctrl+Izquierda

# Asegurarse de que el modo de la terminal sea el correcto
if (( ${+terminfo[smkx]} )) && (( ${+terminfo[rmkx]} )); then
    function zle-line-init() {
        echoti smkx
    }
    function zle-line-finish() {
        echoti rmkx
    }
    zle -N zle-line-init
    zle -N zle-line-finish
fi

# bun completions
[ -s "$HOME/.bun/_bun" ] && source "$HOME/.bun/_bun"

# bun
export BUN_INSTALL="$HOME/.bun"
export PATH="$BUN_INSTALL/bin:$PATH"
# Android SDK
export ANDROID_HOME=/opt/android-sdk
export PATH=$PATH:$ANDROID_HOME/tools:$ANDROID_HOME/tools/bin:$ANDROID_HOME/platform-tools:$ANDROID_HOME/build-tools/34.0.0


# Donde se guarda el historial
HISTFILE=~/.zsh_history
# Cuántos comandos guardar en la sesión actual
HISTSIZE=10000
# Cuántos comandos guardar en el archivo de forma permanente
SAVEHIST=10000

# OPCIONES CRUCIALES:
setopt append_history     # No sobreescribir el archivo, añade al final
setopt share_history      # Comparte el historial entre todas las terminales abiertas
setopt hist_ignore_dups   # No guardes el mismo comando si lo repites
setopt hist_reduce_blanks # Quita espacios innecesarios
eval "$(starship init zsh)"

# Composio CLI
export COMPOSIO_INSTALL_DIR="$HOME/.composio"
export PATH="$COMPOSIO_INSTALL_DIR:$PATH"
export PATH="$PATH:$HOME/.pub-cache/bin"
