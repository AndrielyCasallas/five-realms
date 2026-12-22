-- ============================================================
-- HYPRLAND LUA CONFIG
-- Organizada para reflejar hyprland.conf
-- ============================================================

------------------
---- MONITORS ----
------------------

-- Pantalla principal (Laptop) fija en su origen

-- Lector dinámico de pantallas en Lua (controlado por Wofi)
local monitor_config = os.getenv("HOME") .. "/.config/hypr/monitors_config.lua"
local ok, err = pcall(dofile, monitor_config)

if not ok then
	-- Fallback de seguridad si el archivo aún no existe
	hl.monitor({ output = "eDP-1", mode = "preferred", position = "0x0", scale = "1" })
	hl.monitor({ output = "", mode = "preferred", position = "auto", scale = "1" })
end

---------------------
---- MY PROGRAMS ----
---------------------

local terminal = "kitty"
local fileManager = "thunar"
local menu = "rofi -show drun"
local mainMod = "SUPER"

-------------------
---- AUTOSTART ----
-------------------

hl.on("hyprland.start", function()
	hl.exec_cmd("awww-daemon")
	hl.exec_cmd("waybar")
	hl.exec_cmd("swaync")
	hl.exec_cmd("hypridle")
	hl.exec_cmd("gsettings set org.gnome.desktop.interface color-scheme 'prefer-dark'")
	-- Tema activo (fondo + bordes + colores) — ver ~/.local/bin/theme-switch
	hl.exec_cmd("sleep 1 && ~/.local/bin/theme-switch --restore")
	hl.exec_cmd("nwg-dock-hyprland -p left -d -i 48 -c 'wofi --show drun'")
end)

-------------------------------
---- ENVIRONMENT VARIABLES ----
-------------------------------

hl.env("XCURSOR_SIZE", "24")
hl.env("HYPRCURSOR_SIZE", "24")
hl.env("GTK_THEME", "Adwaita-dark")

-----------------------
---- LOOK AND FEEL ----
-----------------------

hl.config({
	general = {
		gaps_in = 3,
		gaps_out = 7,
		border_size = 1,

		-- En hyprland.conf la segunda asignación de active_border prevalece.
		col = {
			active_border = "rgba(595959aa)",
			inactive_border = "rgba(222222aa)",
		},

		resize_on_border = false,
		allow_tearing = false,
		layout = "dwindle",
	},

	decoration = {
		rounding = 12,
		rounding_power = 2,
		active_opacity = 0.93,
		inactive_opacity = 0.85,

		shadow = {
			enabled = true,
			range = 25,
			render_power = 4,
			color = 0x99000000,
		},

		blur = {
			enabled = true,
			size = 6,
			passes = 3,
			ignore_opacity = true,
			new_optimizations = true,
		},
	},

	animations = {
		enabled = false,
	},

	misc = {
		force_default_wallpaper = 0,
		disable_hyprland_logo = true,
	},

	xwayland = {
		force_zero_scaling = true,
	},
})

---------------------------
---- CURVES/ANIMATIONS ----
---------------------------

hl.curve("easeOutQuint", { type = "bezier", points = { { 0.23, 1 }, { 0.32, 1 } } })
hl.curve("easeInOutCubic", { type = "bezier", points = { { 0.65, 0.05 }, { 0.36, 1 } } })
hl.curve("linear", { type = "bezier", points = { { 0, 0 }, { 1, 1 } } })
hl.curve("almostLinear", { type = "bezier", points = { { 0.5, 0.5 }, { 0.75, 1 } } })
hl.curve("quick", { type = "bezier", points = { { 0.15, 0 }, { 0.1, 1 } } })

hl.animation({ leaf = "global", enabled = true, speed = 10, bezier = "default" })
hl.animation({ leaf = "border", enabled = true, speed = 5.39, bezier = "easeOutQuint" })
hl.animation({ leaf = "windows", enabled = true, speed = 4.79, bezier = "easeOutQuint" })
hl.animation({ leaf = "windowsIn", enabled = true, speed = 4.1, bezier = "easeOutQuint", style = "popin 87%" })
hl.animation({ leaf = "windowsOut", enabled = true, speed = 1.49, bezier = "linear", style = "popin 87%" })
hl.animation({ leaf = "fadeIn", enabled = true, speed = 1.73, bezier = "almostLinear" })
hl.animation({ leaf = "fadeOut", enabled = true, speed = 1.46, bezier = "almostLinear" })
hl.animation({ leaf = "fade", enabled = true, speed = 3.03, bezier = "quick" })
hl.animation({ leaf = "layers", enabled = true, speed = 3.81, bezier = "easeOutQuint" })
hl.animation({ leaf = "layersIn", enabled = true, speed = 4, bezier = "easeOutQuint", style = "fade" })
hl.animation({ leaf = "layersOut", enabled = true, speed = 1.5, bezier = "linear", style = "fade" })
hl.animation({ leaf = "fadeLayersIn", enabled = true, speed = 1.79, bezier = "almostLinear" })
hl.animation({ leaf = "fadeLayersOut", enabled = true, speed = 1.39, bezier = "almostLinear" })
hl.animation({ leaf = "workspaces", enabled = true, speed = 1.94, bezier = "almostLinear", style = "fade" })
hl.animation({ leaf = "workspacesIn", enabled = true, speed = 1.21, bezier = "almostLinear", style = "fade" })
hl.animation({ leaf = "workspacesOut", enabled = true, speed = 1.94, bezier = "almostLinear", style = "fade" })
hl.animation({ leaf = "zoomFactor", enabled = true, speed = 7, bezier = "quick" })

-----------------
---- LAYOUTS ----
-----------------

hl.config({
	dwindle = {
		preserve_split = true,
		-- Ventanas nuevas siempre a la derecha, o abajo si la pantalla está vertical
		force_split = 2,
	},
	master = {
		new_status = "master",
	},
})

---------------
---- INPUT ----
---------------

hl.config({
	input = {
		kb_layout = "latam",
		kb_variant = "",
		kb_model = "",
		kb_options = "",
		kb_rules = "",
		follow_mouse = 1,
		sensitivity = 0,

		touchpad = {
			natural_scroll = false,
		},
	},
})

hl.gesture({
	fingers = 3,
	direction = "horizontal",
	action = "workspace",
})

-- Mouse
hl.device({
	name = "epic-mouse-v1",
	sensitivity = -0.5,
})

-- VINSA tablet
hl.device({
	name = "sz-peng-yi-ltd.--[t501]-driver-inside-tablet",
	output = "eDP-1",
	region_position = { 0, 0 },
	region_size = { 1920, 1080 },
})

hl.device({
	name = "sz-peng-yi-ltd.--[t501]-driver-inside-tablet-1",
	output = "eDP-1",
	region_position = { 0, 0 },
	region_size = { 1920, 1080 },
})

---------------------
---- KEYBINDINGS ----
---------------------

-- Aplicaciones y sistema
hl.bind(mainMod .. " + D", hl.dsp.exec_cmd(menu))
hl.bind(mainMod .. " + T", hl.dsp.exec_cmd("~/.local/bin/theme-switch"))
hl.bind(mainMod .. " + CONTROL + L", hl.dsp.exec_cmd("hyprlock"))
hl.bind(mainMod .. " + Return", hl.dsp.exec_cmd(terminal))
hl.bind(mainMod .. " + Q", hl.dsp.window.close())
hl.bind(mainMod .. " + E", hl.dsp.exec_cmd(fileManager))
hl.bind(mainMod .. " + V", hl.dsp.window.float({ action = "toggle" }))
hl.bind(mainMod .. " + R", hl.dsp.exec_cmd(menu))
hl.bind(
	mainMod .. " + M",
	hl.dsp.exec_cmd("command -v hyprshutdown >/dev/null 2>&1 && hyprshutdown || hyprctl dispatch 'hl.dsp.exit()'")
)

-- Kill forzado
hl.bind(mainMod .. " + ALT + Q", hl.dsp.exec_cmd("kill -9 \"$(hyprctl activewindow -j | jq -r .pid)\""))
hl.bind(mainMod .. " + SHIFT + ALT + G", hl.dsp.exec_cmd("~/.config/hypr/scripts/gamemode.sh"))

hl.bind(mainMod .. " + L", hl.dsp.exec_cmd("~/.config/hypr/scripts/monitor-menu.sh"))
-- Monitores
hl.bind(mainMod .. " + O", hl.dsp.focus({ monitor = "eDP-1" }))
hl.bind(mainMod .. " + P", hl.dsp.focus({ monitor = "HDMI-A-1" }))
hl.bind(mainMod .. " + SHIFT + O", hl.dsp.window.move({ monitor = "eDP-1" }))
hl.bind(mainMod .. " + SHIFT + P", hl.dsp.window.move({ monitor = "HDMI-A-1" }))

-- Rotar el monitor enfocado (temporal: hyprctl reload vuelve a lo guardado)
local monitor_specs = {
	["eDP-1"] = { mode = "1920x1080@60", position = "0x0" },
	["HDMI-A-1"] = { mode = "1680x1050@60", position = "auto" },
}

local function rotate(transform)
	return function()
		local mon = hl.get_active_monitor()
		local spec = mon and monitor_specs[mon.name]
		if not spec then
			return
		end
		hl.monitor({
			output = mon.name,
			mode = spec.mode,
			position = spec.position,
			scale = "1",
			transform = transform,
		})
	end
end

hl.bind(mainMod .. " + ALT + up", rotate(0)) -- Normal
hl.bind(mainMod .. " + ALT + right", rotate(1)) -- Vertical 90°
hl.bind(mainMod .. " + ALT + down", rotate(2)) -- Invertida 180°
hl.bind(mainMod .. " + ALT + left", rotate(3)) -- Vertical 270°

-- Movimiento del foco
hl.bind(mainMod .. " + left", hl.dsp.focus({ direction = "left" }))
hl.bind(mainMod .. " + right", hl.dsp.focus({ direction = "right" }))
hl.bind(mainMod .. " + up", hl.dsp.focus({ direction = "up" }))
hl.bind(mainMod .. " + down", hl.dsp.focus({ direction = "down" }))

-- Mover la ventana dentro de la misma pantalla (SUPER + SHIFT + flechas).
-- En el borde no salta al otro monitor; para eso están SUPER + SHIFT + O / P.
local function move_here(direction)
	return function()
		hl.config({ binds = { window_direction_monitor_fallback = false } })
		hl.dispatch(hl.dsp.window.move({ direction = direction }))
		hl.config({ binds = { window_direction_monitor_fallback = true } })
	end
end

hl.bind(mainMod .. " + SHIFT + left", move_here("left"))
hl.bind(mainMod .. " + SHIFT + right", move_here("right"))
hl.bind(mainMod .. " + SHIFT + up", move_here("up"))
hl.bind(mainMod .. " + SHIFT + down", move_here("down"))
-- Voltear la división: lado a lado <-> arriba/abajo (útil al girar la pantalla)
hl.bind(mainMod .. " + J", hl.dsp.layout("togglesplit"))

-- Workspaces 1-10
for i = 1, 10 do
	local key = i % 10
	hl.bind(mainMod .. " + " .. key, hl.dsp.focus({ workspace = i }))
	hl.bind(mainMod .. " + SHIFT + " .. key, hl.dsp.window.move({ workspace = i }))
end

-- Scratchpad
hl.bind(mainMod .. " + U", hl.dsp.workspace.toggle_special("magic"))
hl.bind(mainMod .. " + SHIFT + U", hl.dsp.window.move({ workspace = "special:magic" }))

-- Capturas
hl.bind("Print", hl.dsp.exec_cmd("~/.config/hypr/scripts/screenshot.sh"))
hl.bind(mainMod .. " + SHIFT + S", hl.dsp.exec_cmd("~/.config/hypr/scripts/screenshot.sh area"))

-- Multimedia y brillo
hl.bind(
	"XF86AudioRaiseVolume",
	hl.dsp.exec_cmd("wpctl set-volume -l 1 @DEFAULT_AUDIO_SINK@ 5%+"),
	{ locked = true, repeating = true }
)
hl.bind(
	"XF86AudioLowerVolume",
	hl.dsp.exec_cmd("wpctl set-volume @DEFAULT_AUDIO_SINK@ 5%-"),
	{ locked = true, repeating = true }
)
hl.bind(
	"XF86AudioMute",
	hl.dsp.exec_cmd("wpctl set-mute @DEFAULT_AUDIO_SINK@ toggle"),
	{ locked = true, repeating = true }
)
hl.bind(
	"XF86AudioMicMute",
	hl.dsp.exec_cmd("wpctl set-mute @DEFAULT_AUDIO_SOURCE@ toggle"),
	{ locked = true, repeating = true }
)
hl.bind("XF86MonBrightnessUp", hl.dsp.exec_cmd("brightnessctl set 5%+"), { locked = true, repeating = true })
hl.bind("XF86MonBrightnessDown", hl.dsp.exec_cmd("brightnessctl set 5%-"), { locked = true, repeating = true })
hl.bind("XF86Sleep", hl.dsp.exec_cmd("hyprlock"))

-- Playerctl
hl.bind("XF86AudioNext", hl.dsp.exec_cmd("playerctl next"), { locked = true })
hl.bind("XF86AudioPause", hl.dsp.exec_cmd("playerctl play-pause"), { locked = true })
hl.bind("XF86AudioPlay", hl.dsp.exec_cmd("playerctl play-pause"), { locked = true })
hl.bind("XF86AudioPrev", hl.dsp.exec_cmd("playerctl previous"), { locked = true })

-- Mouse binds
hl.bind(mainMod .. " + mouse_down", hl.dsp.focus({ workspace = "e+1" }))
hl.bind(mainMod .. " + mouse_up", hl.dsp.focus({ workspace = "e-1" }))
hl.bind(mainMod .. " + mouse:272", hl.dsp.window.drag(), { mouse = true })
hl.bind(mainMod .. " + mouse:273", hl.dsp.window.resize(), { mouse = true })

--------------------------------
---- WINDOWS AND WORKSPACES ----
--------------------------------

hl.window_rule({
	name = "suppress-maximize-events",
	match = { class = ".*" },
	suppress_event = "maximize",
})

hl.window_rule({
	name = "fix-xwayland-drags",
	match = { class = "^$", title = "^$", xwayland = true, float = true },
	no_focus = true,
})

hl.window_rule({
	name = "move-hyprland-run",
	match = { class = "hyprland-run" },
	move = "20 monitor_h-120",
	float = true,
})

hl.window_rule({
	name = "rofi-style",
	match = { class = "^(rofi)$" },
	float = true,
})

-- Explorador de archivos: siempre flotando y centrado en la pantalla actual,
-- tanto con SUPER + E (thunar) como desde el navegador (Thunar por D-Bus).
-- Solo la ventana principal ("carpeta - Thunar"), no los diálogos de copia/propiedades.
hl.window_rule({
	name = "explorador-centrado",
	match = { class = "^([Tt]hunar)$", title = ".* - Thunar$" },
	float = true,
	size = "(monitor_w*0.6) (monitor_h*0.65)",
	center = true,
})
