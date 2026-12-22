<div align="center">

# ✦ dotfiles ✦

**Arch Linux · Hyprland · Waybar · Kitty · Rofi · Zsh**

5 temas que cambian **todo** el escritorio con un clic, y un instalador que deja listo
el entorno de desarrollo: Go, Java, Angular, Python, R, VS Code, Docker y más.

![Selector de temas](screenshots/picker.jpg)

</div>

---

## Índice

- [Temas](#temas)
- [Instalación rápida](#instalacion)
- [Opciones del instalador](#opciones)
- [Paquetes](#paquetes)
- [Atajos de teclado](#atajos)
- [Cambiar de tema](#cambiar-tema)
- [Después de instalar](#despues)
- [Estructura del repo](#estructura)
- [Crear un tema nuevo](#crear-tema)
- [Mantenimiento](#mantenimiento)

---

<a id="temas"></a>

## 🎨 Temas

| | Tema | Estilo | Paleta |
|---|---|---|---|
| <img src="screenshots/alucard-wall.jpg" width="220"> | **Alucard** · `alucard` | Rojo sangre futurista: Alucard, sello de restricción, sangre y HUD | `#0a0002` `#ff1a3c` `#ff6a00` |
| <img src="screenshots/seraph-wall.jpg" width="220"> | **Seraph** · `seraph` | Morado "tech divino" sin neón: halo, geometría sagrada y dorado | `#0e0a17` `#a58fd6` `#cfb57a` |
| <img src="screenshots/verdant-wall.jpg" width="220"> | **Verdant** · `verdant` | Verde jade: árbol de circuitos bio-tech | `#06120d` `#2fbf71` `#8fe3b0` |
| <img src="screenshots/solaris-wall.jpg" width="220"> | **Solaris** · `solaris` | Amarillo ámbar: eclipse solar y horizonte retro | `#0f0c05` `#f5c400` `#ff9f1c` |
| <img src="screenshots/tokyo-wall.jpg" width="220"> | **Tokyo Night · 東京** · `tokyo` | Azul y lila: Tokio de noche bajo la lluvia, Torre de Tokio y carteles | `#1a1b26` `#7aa2f7` `#bb9af7` |

Cada tema cambia: **kitty** (colores y cursor), **fastfetch** (logo ASCII propio y etiquetas),
**waybar**, **rofi**, **bordes de Hyprland** (degradado) y el **fondo de pantalla** (con transición).

<details>
<summary><b>📸 Ver capturas de cada tema</b></summary>

### Alucard · No Life King
| Terminal (fastfetch + btop) | Lanzador (rofi) |
|---|---|
| ![](screenshots/alucard-desktop.jpg) | ![](screenshots/alucard-rofi.jpg) |

### Seraph · Divine System
| Terminal (fastfetch + btop) | Lanzador (rofi) |
|---|---|
| ![](screenshots/seraph-desktop.jpg) | ![](screenshots/seraph-rofi.jpg) |

### Verdant · Jade Protocol
| Terminal (fastfetch + btop) | Lanzador (rofi) |
|---|---|
| ![](screenshots/verdant-desktop.jpg) | ![](screenshots/verdant-rofi.jpg) |

### Solaris · Amber Core
| Terminal (fastfetch + btop) | Lanzador (rofi) |
|---|---|
| ![](screenshots/solaris-desktop.jpg) | ![](screenshots/solaris-rofi.jpg) |

### Tokyo Night · 東京
| Terminal (fastfetch + btop) | Lanzador (rofi) |
|---|---|
| ![](screenshots/tokyo-desktop.jpg) | ![](screenshots/tokyo-rofi.jpg) |

</details>

---

<a id="instalacion"></a>

## 🚀 Instalación rápida

**Requisitos:** Arch Linux (o derivada) y, para paquetes de AUR, `yay` o `paru`.

```bash
git clone <url-de-este-repo> ~/Proyects/Scripts/dotfiles
cd ~/Proyects/Scripts/dotfiles

./install.sh --dry-run              # 1. ver qué va a hacer, sin tocar nada
./install.sh --deps all             # 2. instalar TODO: paquetes + configs
```

O por partes:

```bash
./install.sh                        # sólo las configs (enlaces simbólicos + backup)
./install.sh --deps base            # + escritorio (Hyprland, waybar, kitty…)
./install.sh --deps dev             # + desarrollo (Go, Java, Angular, Python, R, VS Code…)
./install.sh --deps apps            # + aplicaciones (Spotify, Discord, Obsidian…)
./install.sh --theme verdant        # elegir el tema inicial
```

> Todo lo que se reemplaza se mueve antes a `~/.dotfiles-backup/<fecha>/`.
> Con enlaces simbólicos, cualquier cambio que hagas en `~/.config/...` queda directamente en este repo.

<a id="opciones"></a>

## ⚙️ Opciones del instalador

| Opción | Qué hace |
|--------|----------|
| `--deps [base\|dev\|apps\|all]` | instala paquetes; por defecto `base`. Se pueden combinar: `--deps base,dev` |
| `--theme <tema>` | tema inicial: `alucard`, `seraph`, `verdant`, `solaris` o `tokyo` |
| `--only "kitty waybar themes"` | instala sólo esos componentes (lista con `--list`) |
| `--copy` | copia los archivos en vez de enlazarlos |
| `--dry-run` | muestra lo que haría sin modificar nada |
| `--wallpapers` | regenera los fondos hechos por script (necesita `python-pillow`) |
| `--uninstall` | quita los enlaces y restaura el último backup |
| `--list` | lista los componentes |
| `--help` | ayuda |

**Componentes:** `hypr` `kitty` `waybar` `rofi` `themes` `nvim` `btop` `kanshi` `mpv`
`nwg-dock-hyprland` `nwg-look` `starship.toml` `shell` (zshrc, p10k, bashrc) `bin` (theme-switch) `apps` (lanzador).

Con `--deps dev`, además de los paquetes, se instalan los **globales de npm** (Angular CLI)
y las **extensiones de VS Code** que falten.

---

<a id="paquetes"></a>

## 📦 Paquetes

Las listas están en [`packages/`](packages/). Una línea por paquete, con un comentario que lo describe.
Las tablas de abajo se generan solas con `python3 tools/update-readme.py`.

<!-- PACKAGES:START -->
| Lista | Paquetes | De AUR | 🆕 Nuevos | Instalar |
|---|---|---|---|---|
| [🖥️ Escritorio](#pkg-base) | 53 | 2 | 0 | `./install.sh --deps base` |
| [💻 Desarrollo](#pkg-dev) | 72 | 11 | 12 | `./install.sh --deps dev` |
| [🎧 Aplicaciones](#pkg-apps) | 20 | 6 | 0 | `./install.sh --deps apps` |
| npm global | 1 | – | – | incluido en `dev` |
| Extensiones VS Code | 53 | – | 3 | incluido en `dev` |

🆕 = no lo tenía instalado, lo añadí para tener un entorno completo.

<a id="pkg-base"></a>

### 🖥️ Escritorio

Hyprland, barra, terminal, fuentes, audio y utilidades. — `packages/base.txt` · `./install.sh --deps base`

#### Hyprland

| Paquete | Descripción | Origen |
|---|---|---|
| `hyprland` | compositor Wayland (gestor de ventanas) | oficial |
| `hypridle` | suspensión / bloqueo por inactividad | oficial |
| `hyprlock` | pantalla de bloqueo | oficial |
| `hyprpaper` | fondos (alternativa) | oficial |
| `awww` | fondos animados con transiciones (lo usa theme-switch) | oficial |
| `xdg-desktop-portal-hyprland` | compartir pantalla, selector de archivos | oficial |
| `qt6-wayland` | apps Qt en Wayland | oficial |
| `rose-pine-hyprcursor` | cursor | AUR |

#### Barra, menús y notificaciones

| Paquete | Descripción | Origen |
|---|---|---|
| `waybar` | barra superior | oficial |
| `swaync` | centro de notificaciones | oficial |
| `libnotify` | notify-send | oficial |
| `rofi` | lanzador de apps y selector de temas | oficial |
| `wofi` | lanzador alternativo (dock) | oficial |
| `nwg-dock-hyprland` | dock lateral | oficial |
| `nwg-look` | temas GTK | oficial |

#### Terminal y shell

| Paquete | Descripción | Origen |
|---|---|---|
| `kitty` | terminal | oficial |
| `fastfetch` | info del sistema al abrir la terminal | oficial |
| `zsh` | shell | oficial |
| `zsh-autosuggestions` | autocompletado tipo fish | oficial |
| `zsh-syntax-highlighting` | resaltado de comandos | oficial |
| `starship` | prompt | oficial |
| `btop` | monitor de recursos | oficial |
| `neovim` | editor en terminal | oficial |

#### Fuentes e iconos

| Paquete | Descripción | Origen |
|---|---|---|
| `ttf-jetbrains-mono-nerd` | fuente principal (iconos Nerd) | oficial |
| `ttf-firacode-nerd` | fuente alternativa | oficial |
| `ttf-meslo-nerd-font-powerlevel10k` | fuente para p10k | AUR |
| `noto-fonts-cjk` | chino/japonés/coreano | oficial |
| `noto-fonts-emoji` | emojis | oficial |
| `otf-font-awesome` | iconos de waybar | oficial |
| `papirus-icon-theme` | iconos de apps | oficial |

#### Audio, red y bluetooth

| Paquete | Descripción | Origen |
|---|---|---|
| `pipewire` | servidor de audio | oficial |
| `pipewire-alsa` | compatibilidad ALSA | oficial |
| `pipewire-jack` | compatibilidad JACK | oficial |
| `pipewire-pulse` | compatibilidad PulseAudio | oficial |
| `wireplumber` | gestor de sesión de pipewire | oficial |
| `pavucontrol` | control de volumen | oficial |
| `networkmanager` | red / wifi | oficial |
| `bluez` | bluetooth | oficial |
| `bluez-utils` | bluetoothctl | oficial |
| `blueman` | gestor gráfico de bluetooth | oficial |

#### Utilidades del escritorio

| Paquete | Descripción | Origen |
|---|---|---|
| `grim` | capturas de pantalla | oficial |
| `slurp` | seleccionar región para capturas | oficial |
| `wl-clipboard` | portapapeles (wl-copy / wl-paste) | oficial |
| `brightnessctl` | brillo de pantalla | oficial |
| `playerctl` | teclas multimedia (play, siguiente…) | oficial |
| `kanshi` | perfiles de monitores | oficial |
| `thunar` | explorador de archivos | oficial |
| `thunar-archive-plugin` | comprimir/extraer desde thunar | oficial |
| `xarchiver` | gestor de archivos comprimidos | oficial |
| `mpv` | reproductor de video | oficial |
| `jq` | JSON en scripts (waybar, hyprctl) | oficial |
| `rsync` | copias (instalador) | oficial |
| `python-pillow` | generar los fondos de los temas | oficial |

<a id="pkg-dev"></a>

### 💻 Desarrollo

Editores, lenguajes, contenedores y herramientas de terminal. — `packages/dev.txt` · `./install.sh --deps dev`

#### Editores e IDEs

| Paquete | Descripción | Origen |
|---|---|---|
| `visual-studio-code-bin` | VS Code (extensiones en vscode-extensions.txt) | AUR |
| `intellij-idea-oss` | IDE para Java / Kotlin | oficial |
| `neovim` | editor en terminal (LazyVim) | oficial |
| `kiro-ide` | IDE con IA | AUR |
| `antigravity` | IDE con IA | AUR |
| `postman-bin` | probar APIs | AUR |
| `sqlitebrowser` | explorar bases SQLite | oficial |

#### Git

| Paquete | Descripción | Origen |
|---|---|---|
| `git` | control de versiones | oficial |
| `git-lfs` | archivos grandes en git | oficial |
| `github-cli` | gh: PRs, issues, repos | oficial |
| `lazygit` 🆕 | interfaz de git en terminal | oficial |

#### Go

| Paquete | Descripción | Origen |
|---|---|---|
| `go` | compilador y toolchain | oficial |
| `gopls` 🆕 | language server | oficial |
| `delve` 🆕 | debugger | oficial |
| `golangci-lint` 🆕 | linter | oficial |

#### Java

| Paquete | Descripción | Origen |
|---|---|---|
| `jdk21-openjdk` | JDK 21 (LTS) | oficial |
| `jdk17-openjdk` | JDK 17 (LTS) | oficial |
| `maven` 🆕 | build / dependencias | oficial |
| `gradle` 🆕 | build / dependencias | oficial |

#### Node · TypeScript · Angular

| Paquete | Descripción | Origen |
|---|---|---|
| `nodejs` | runtime JavaScript | oficial |
| `npm` | gestor de paquetes | oficial |
| `pnpm` | gestor de paquetes rápido | oficial |
| `typescript` 🆕 | compilador tsc · Angular CLI va en npm-global.txt | oficial |

#### Python

| Paquete | Descripción | Origen |
|---|---|---|
| `python` | intérprete | oficial |
| `python-pip` | gestor de paquetes | oficial |
| `uv` 🆕 | entornos y paquetes muy rápido | oficial |
| `python-virtualenv` 🆕 | entornos virtuales | oficial |
| `pyright` 🆕 | language server / type checker | oficial |
| `python-numpy` | cálculo numérico | oficial |

#### R

| Paquete | Descripción | Origen |
|---|---|---|
| `r` | lenguaje R | oficial |
| `gcc-fortran` 🆕 | compilar paquetes de CRAN | oficial |
| `rstudio-desktop-bin` | IDE para R | AUR |

#### C / C++ / Rust

| Paquete | Descripción | Origen |
|---|---|---|
| `base-devel` | gcc, make y herramientas de compilación | oficial |
| `clang` | compilador C/C++ y clangd | oficial |
| `cmake` | sistema de build | oficial |
| `ninja` | build rápido | oficial |
| `rust` | compilador Rust y cargo | oficial |

#### Flutter / Android / .NET

| Paquete | Descripción | Origen |
|---|---|---|
| `flutter-bin` | SDK de Flutter | AUR |
| `android-sdk` | SDK de Android | AUR |
| `android-sdk-platform-tools` | adb, fastboot | AUR |
| `android-sdk-build-tools` | herramientas de build | AUR |
| `android-sdk-cmdline-tools-latest` | sdkmanager | AUR |
| `android-platform` | plataforma Android | AUR |
| `android-udev` | permisos USB para dispositivos | oficial |
| `dotnet-runtime` | runtime .NET | oficial |

#### Contenedores · Cloud · DevOps

| Paquete | Descripción | Origen |
|---|---|---|
| `docker` | contenedores | oficial |
| `docker-buildx` | builds multi-plataforma | oficial |
| `docker-compose` | orquestar contenedores | oficial |
| `lazydocker` 🆕 | interfaz de docker en terminal | oficial |
| `kubectl` | cliente de Kubernetes | oficial |
| `minikube` | Kubernetes local | oficial |
| `helm` | paquetes de Kubernetes | oficial |
| `terraform` | infraestructura como código | oficial |
| `ansible` | automatización | oficial |
| `tailscale` | VPN mesh | oficial |

#### IA local

| Paquete | Descripción | Origen |
|---|---|---|
| `ollama` | modelos de lenguaje locales | oficial |

#### Utilidades de terminal

| Paquete | Descripción | Origen |
|---|---|---|
| `ripgrep` | rg: búsqueda rápida en archivos | oficial |
| `fd` | find moderno | oficial |
| `fzf` | buscador difuso | oficial |
| `bat` | cat con resaltado | oficial |
| `eza` | ls moderno | oficial |
| `lsd` | ls con iconos | oficial |
| `zoxide` | cd inteligente (z) | oficial |
| `yazi` | explorador de archivos en terminal | oficial |
| `glow` | leer markdown en terminal | oficial |
| `gum` | componentes para scripts de shell | oficial |
| `wget` | descargas | oficial |
| `openssh` | ssh | oficial |
| `openbsd-netcat` | nc | oficial |
| `7zip` | comprimir/extraer | oficial |
| `unzip` | zip | oficial |
| `unrar` | rar | oficial |

<a id="pkg-apps"></a>

### 🎧 Aplicaciones

Música, comunicación, productividad, diseño y juegos. — `packages/apps.txt` · `./install.sh --deps apps`

#### Música y multimedia

| Paquete | Descripción | Origen |
|---|---|---|
| `spotify-launcher` | Spotify oficial (tú usas spotify-adblock de AUR) | oficial |
| `ytermusic-bin` | YouTube Music en terminal | AUR |
| `youtube-music-cli-bin` | YouTube Music en terminal | AUR |
| `mpv` | reproductor de video | oficial |
| `obs-studio` | grabar / transmitir | oficial |
| `shotcut` | editor de video | oficial |
| `audacity` | editor de audio | oficial |

#### Comunicación

| Paquete | Descripción | Origen |
|---|---|---|
| `discord` | chat | oficial |
| `telegram-desktop` | chat | oficial |
| `teams-for-linux` | Microsoft Teams | AUR |

#### Productividad

| Paquete | Descripción | Origen |
|---|---|---|
| `firefox` | navegador | oficial |
| `obsidian` | notas en markdown | oficial |
| `onlyoffice-bin` | suite ofimática | AUR |
| `super-productivity` | tareas y pomodoro | oficial |
| `localsend-bin` | pasar archivos al celular | AUR |

#### Diseño

| Paquete | Descripción | Origen |
|---|---|---|
| `gimp` | edición de imágenes | oficial |
| `inkscape` | gráficos vectoriales | oficial |

#### Juegos

| Paquete | Descripción | Origen |
|---|---|---|
| `steam` | Steam | oficial |
| `heroic-games-launcher-bin` | Epic / GOG | AUR |
| `prismlauncher` | Minecraft | oficial |

### 📦 Globales de npm

Se instalan en `~/.local` (sin sudo) — `packages/npm-global.txt`

| Paquete | Descripción | Origen |
|---|---|---|
| `@angular/cli` | ng: crear y servir proyectos Angular | AUR |

### 🧩 Extensiones de VS Code

`packages/vscode-extensions.txt`

<details>
<summary>Ver las 53 extensiones</summary>

| Extensión | Descripción |
|---|---|
| `aaron-bond.better-comments` | Comentarios resaltados |
| `circlecodesolution.ccs-flutter-color` | Colores en Flutter |
| `cweijan.dbclient-jdbc` | Cliente de BD (JDBC) |
| `cweijan.vscode-database-client2` | Cliente de bases de datos |
| `dart-code.dart-code` | Dart |
| `dart-code.flutter` | Flutter |
| `davidanson.vscode-markdownlint` | Linter de Markdown |
| `doggy8088.quicktype-refresh` | JSON → tipos |
| `elaverde.image-shelf` | Imágenes en el editor |
| `felixangelov.bloc` | Flutter BLoC |
| `github.vscode-github-actions` | GitHub Actions |
| `golang.go` | Go |
| `gruntfuggly.activitusbar` | Barra de actividad |
| `hashicorp.terraform` | Terraform |
| `icrawl.discord-vscode` | Estado en Discord |
| `itsrennyman.snippets-photo-shoot` | Capturas de código |
| `jeroen-meijer.pubspec-assist` | Dependencias de Dart |
| `kevinrose.vsc-python-indent` | Indentación de Python |
| `mechatroner.rainbow-csv` | CSV con colores |
| `mgesbert.python-path` | Rutas de Python |
| `ms-azuretools.vscode-containers` | Docker / contenedores |
| `ms-python.debugpy` | Debugger de Python |
| `ms-python.python` | Python |
| `ms-python.vscode-pylance` | Pylance |
| `ms-python.vscode-python-envs` | Entornos de Python |
| `ms-toolsai.jupyter` | Jupyter |
| `ms-toolsai.jupyter-keymap` | Atajos de Jupyter |
| `ms-toolsai.jupyter-renderers` | Gráficos de Jupyter |
| `ms-toolsai.vscode-jupyter-cell-tags` | Tags de celdas |
| `ms-toolsai.vscode-jupyter-slideshow` | Slides de Jupyter |
| `ms-vscode-remote.remote-containers` | Dev Containers |
| `ms-vscode-remote.remote-ssh` | Remote SSH |
| `ms-vscode-remote.remote-ssh-edit` | Editar config SSH |
| `ms-vscode.cmake-tools` | CMake |
| `ms-vscode.cpp-devtools` | C++ devtools |
| `ms-vscode.cpptools` | C/C++ |
| `ms-vscode.cpptools-extension-pack` | Pack C/C++ |
| `ms-vscode.cpptools-themes` | Temas C++ |
| `ms-vscode.remote-explorer` | Explorador remoto |
| `ms-vscode.vscode-typescript-next` | TypeScript nightly |
| `nash.awesome-flutter-snippets` | Snippets de Flutter |
| `pkief.material-icon-theme` | Iconos Material |
| `rangav.vscode-thunder-client` | Cliente REST |
| `ritwickdey.liveserver` | Live Server |
| `tal7aouy.rainbow-bracket` | Llaves de colores |
| `teabyii.ayu` | Tema Ayu |
| `tyriar.lorem-ipsum` | Lorem ipsum |
| `usernamehw.errorlens` | Errores en línea |
| `vscjava.vscode-gradle` | Gradle |
| `zainchen.json` | JSON |
| `angular.ng-template` 🆕 | Angular Language Service |
| `vscjava.vscode-java-pack` 🆕 | Java |
| `reditorsupport.r` 🆕 | R |

</details>
<!-- PACKAGES:END -->

---

<a id="atajos"></a>

## ⌨️ Atajos de teclado

`Super` = tecla Windows.

| Atajo | Acción |
|---|---|
| `Super + Enter` | Terminal (kitty) |
| `Super + D` / `Super + R` | Lanzador de apps (rofi) |
| `Super + T` | **Selector de temas** |
| `Super + E` | Archivos (thunar) |
| `Super + Q` | Cerrar ventana |
| `Super + Alt + Q` | Forzar cierre (kill -9) |
| `Super + V` | Ventana flotante on/off |
| `Super + J` | Cambiar división (horizontal ↔ vertical) |
| `Super + ←↑→↓` | Mover el foco |
| `Super + Shift + ←↑→↓` | Mover la ventana |
| `Super + 1…0` | Ir al workspace 1–10 |
| `Super + Shift + 1…0` | Mover ventana al workspace |
| `Super + U` / `Super + Shift + U` | Scratchpad: mostrar / enviar ventana |
| `Super + O` / `Super + P` | Foco al monitor del portátil / HDMI |
| `Super + Shift + O` / `Super + Shift + P` | Mover ventana a ese monitor |
| `Super + L` | Menú de monitores |
| `Super + Alt + ←↑→↓` | Rotar pantalla |
| `Super + Ctrl + L` | Bloquear (hyprlock) |
| `Super + Shift + Alt + G` | Modo juego |
| `Impr Pant` / `Super + Shift + S` | Captura de pantalla / de una región |
| `Super + rueda` | Workspace siguiente / anterior |
| `Super + clic izq / der` | Mover / redimensionar ventana |
| Teclas multimedia | Volumen, brillo, play/pausa, siguiente/anterior |

<a id="cambiar-tema"></a>

## 🎭 Cambiar de tema

| Desde | Cómo |
|---|---|
| Teclado | `Super + T` abre el selector con la vista previa de cada fondo |
| Waybar | botón **󰏘** a la izquierda: clic = selector · clic derecho = siguiente tema |
| Rofi | buscar **"Cambiar tema"** |
| Terminal | `theme-switch` · `theme-switch solaris` · `theme-switch --next` · `theme-switch --list` |

Al iniciar sesión, Hyprland ejecuta `theme-switch --restore` y vuelve a aplicar el último tema.

<a id="despues"></a>

## ✅ Después de instalar

```bash
chsh -s "$(which zsh)"                               # usar zsh como shell
sudo systemctl enable --now docker                   # activar Docker
sudo usermod -aG docker "$USER"                      # usar docker sin sudo (cerrar sesión después)
sudo systemctl enable --now NetworkManager bluetooth # red y bluetooth
```

- Comprueba que `~/.local/bin` está en tu `PATH` (ahí quedan `theme-switch` y `ng`).
- En Neovim, al abrirlo por primera vez, LazyVim instala sus plugins.

---

<a id="estructura"></a>

## 🗂 Estructura del repo

```
dotfiles/
├── install.sh              instalador completo
├── config/                 → ~/.config/<x>
│   ├── hypr/               Hyprland (hyprland.lua, hyprlock, hypridle, scripts/)
│   ├── kitty/              base de kitty (los colores vienen del tema)
│   ├── waybar/             barra (el estilo importa los colores del tema)
│   ├── rofi/               lanzador + themes/dotfiles.rasi y theme-picker.rasi
│   ├── themes/             los 5 temas
│   └── nvim/ btop/ kanshi/ mpv/ nwg-*/ starship.toml
├── home/                   → ~/.zshrc, ~/.p10k.zsh, ~/.bashrc
├── bin/theme-switch        → ~/.local/bin/theme-switch
├── applications/           lanzador "Cambiar tema" para rofi
├── packages/               listas de paquetes (base, dev, apps, npm, vscode)
├── tools/
│   ├── update-readme.py    regenera la sección de paquetes de este README
│   └── wallpapers/         scripts de Python que generan los fondos
└── screenshots/            capturas del README
```

Cada tema (`config/themes/<tema>/`) tiene:

| Archivo | Para qué |
|---|---|
| `theme.sh` | nombre, descripción, bordes de Hyprland, fondo y transición |
| `kitty.conf` | colores de kitty |
| `waybar.css` | colores de waybar (`@define-color`) |
| `rofi.rasi` | colores de rofi |
| `fastfetch.jsonc` + `logo.txt` | fastfetch y su logo ASCII |
| `wallpaper.png` / `.jpg` | fondo de pantalla |

<a id="crear-tema"></a>

## 🧪 Crear un tema nuevo

1. `cp -r config/themes/seraph config/themes/mitema`
2. Cambia los colores en `kitty.conf`, `waybar.css`, `rofi.rasi`, `fastfetch.jsonc` y `theme.sh`.
3. Pon tu `wallpaper.png` (o `.jpg`, y cambia `WALLPAPER` en `theme.sh`).
4. Aparece solo en el selector (`Super + T`).

<a id="mantenimiento"></a>

## 🔧 Mantenimiento

| Tarea | Comando |
|---|---|
| Agregar un paquete | añádelo a `packages/<lista>.txt` con `# descripción` y corre `python3 tools/update-readme.py` |
| Actualizar las extensiones de VS Code | `code --list-extensions` y pégalas en `packages/vscode-extensions.txt` |
| Regenerar los fondos | `./install.sh --wallpapers` |
| Desinstalar | `./install.sh --uninstall` |
