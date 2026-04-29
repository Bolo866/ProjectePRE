# app_view.py
import tkinter as tk
from tkinter import messagebox, ttk

# ── Paleta de colores ──────────────────────────────────────────────────────────
BG_DARK      = "#0D1117"
BG_CARD      = "#161B22"
BG_INPUT     = "#21262D"
ACCENT       = "#58A6FF"
ACCENT2      = "#3FB950"
ACCENT3      = "#F78166"
ACCENT4      = "#D2A8FF"
ACCENT_WARN  = "#E3B341"
TEXT_PRI     = "#E6EDF3"
TEXT_SEC     = "#8B949E"
TEXT_MUTED   = "#484F58"
BORDER       = "#30363D"

CATEGORY_COLORS = {
    "Cocina":         "#F78166",
    "Climatización":  "#58A6FF",
    "Entretenimiento":"#D2A8FF",
    "Iluminación":    "#E3B341",
    "Lavado":         "#3FB950",
    "Otro":           "#8B949E",
}

FONT_TITLE  = ("Segoe UI", 22, "bold")
FONT_H2     = ("Segoe UI", 14, "bold")
FONT_H3     = ("Segoe UI", 11, "bold")
FONT_BODY   = ("Segoe UI", 10)
FONT_SMALL  = ("Segoe UI", 9)
FONT_MONO   = ("Consolas", 10)

def styled_button(parent, text, command=None, style="primary", width=22, pady=6):
    colors = {
        "primary":  (ACCENT,   BG_DARK),
        "success":  (ACCENT2,  BG_DARK),
        "danger":   (ACCENT3,  BG_DARK),
        "warning":  (ACCENT_WARN, BG_DARK),
        "ghost":    (BG_INPUT, TEXT_PRI),
    }
    bg, fg = colors.get(style, colors["primary"])
    btn = tk.Button(
        parent, text=text, command=command,
        bg=bg, fg=fg if style != "ghost" else TEXT_PRI,
        font=FONT_H3, relief="flat", cursor="hand2",
        activebackground=ACCENT, activeforeground=BG_DARK,
        padx=12, pady=pady, width=width, bd=0
    )
    btn.bind("<Enter>", lambda e: btn.config(bg=_lighten(bg)))
    btn.bind("<Leave>", lambda e: btn.config(bg=bg))
    return btn

def _lighten(hex_color):
    try:
        r = min(255, int(hex_color[1:3], 16) + 25)
        g = min(255, int(hex_color[3:5], 16) + 25)
        b = min(255, int(hex_color[5:7], 16) + 25)
        return f"#{r:02x}{g:02x}{b:02x}"
    except Exception:
        return hex_color

def styled_entry(parent, width=32, show=None):
    e = tk.Entry(parent, width=width, bg=BG_INPUT, fg=TEXT_PRI,
                 insertbackground=ACCENT, font=FONT_BODY,
                 relief="flat", bd=0, highlightthickness=1,
                 highlightbackground=BORDER, highlightcolor=ACCENT)
    if show:
        e.config(show=show)
    return e

def styled_label(parent, text, font=None, fg=None, bg=None, anchor="w", **kw):
    return tk.Label(parent, text=text,
                    font=font or FONT_BODY,
                    fg=fg or TEXT_PRI,
                    bg=bg or BG_DARK,
                    anchor=anchor, **kw)

def card_frame(parent, padx=16, pady=12):
    f = tk.Frame(parent, bg=BG_CARD, relief="flat",
                 highlightthickness=1, highlightbackground=BORDER)
    f.pack(fill="x", padx=padx, pady=(0, 10))
    return f

# ─────────────────────────────────────────────────────────────────────────────


class AppView:
    def __init__(self, root):
        self.root = root
        self.root.title("⚡ EndesaTeRoba — Gestor de Consumo")
        self.root.geometry("520x700")
        self.root.configure(bg=BG_DARK)
        self.root.resizable(False, False)

        # TTK style for Combobox
        style = ttk.Style()
        style.theme_use("default")
        style.configure("Dark.TCombobox",
                        fieldbackground=BG_INPUT, background=BG_INPUT,
                        foreground=TEXT_PRI, arrowcolor=ACCENT,
                        bordercolor=BORDER, lightcolor=BORDER,
                        darkcolor=BORDER, selectbackground=ACCENT,
                        selectforeground=BG_DARK)

        self.container = tk.Frame(root, bg=BG_DARK)
        self.container.pack(fill="both", expand=True)
        self.container.grid_rowconfigure(0, weight=1)
        self.container.grid_columnconfigure(0, weight=1)

        self.frames = {}
        self._crear_pantalla_login()
        self._crear_pantalla_menu()
        self._crear_pantalla_registro()
        self._crear_pantalla_estadisticas()
        self._crear_pantalla_config()

    # ── Navegación ──────────────────────────────────────────────────────────
    def mostrar_pantalla(self, nombre):
        self.frames[nombre].tkraise()

    # ── LOGIN ────────────────────────────────────────────────────────────────
    def _crear_pantalla_login(self):
        frame = tk.Frame(self.container, bg=BG_DARK)
        frame.grid(row=0, column=0, sticky="nsew")
        self.frames["Login"] = frame

        # Header decorativo
        header = tk.Frame(frame, bg=ACCENT, height=5)
        header.pack(fill="x", side="top")

        center = tk.Frame(frame, bg=BG_DARK)
        center.pack(expand=True)

        # Logo / título
        tk.Label(center, text="⚡", font=("Segoe UI Emoji", 48),
                 bg=BG_DARK, fg=ACCENT).pack(pady=(0, 4))
        tk.Label(center, text="EndesaTeRoba", font=("Segoe UI", 28, "bold"),
                 bg=BG_DARK, fg=TEXT_PRI).pack()
        tk.Label(center, text="Gestor inteligente de consumo eléctrico",
                 font=FONT_SMALL, bg=BG_DARK, fg=TEXT_SEC).pack(pady=(2, 30))

        # Card login
        card = tk.Frame(center, bg=BG_CARD, relief="flat",
                        highlightthickness=1, highlightbackground=BORDER)
        card.pack(padx=40, pady=10, fill="x")
        inner = tk.Frame(card, bg=BG_CARD)
        inner.pack(padx=24, pady=24, fill="x")

        styled_label(inner, "Usuario", bg=BG_CARD, fg=TEXT_SEC,
                     font=FONT_SMALL).pack(anchor="w")
        self.entry_usuario = styled_entry(inner, width=30)
        self.entry_usuario.pack(pady=(2, 12), fill="x")

        styled_label(inner, "Contraseña", bg=BG_CARD, fg=TEXT_SEC,
                     font=FONT_SMALL).pack(anchor="w")
        self.entry_password = styled_entry(inner, width=30, show="●")
        self.entry_password.pack(pady=(2, 20), fill="x")

        self.btn_login = styled_button(inner, "Iniciar sesión →", style="primary", width=28)
        self.btn_login.pack(fill="x")

        tk.Label(inner, text="Demo: admin / 1234", font=FONT_SMALL,
                 bg=BG_CARD, fg=TEXT_MUTED).pack(pady=(8, 0))

        # Bind Enter key
        self.entry_password.bind("<Return>", lambda e: self.btn_login.invoke())
        self.entry_usuario.bind("<Return>", lambda e: self.entry_password.focus())

    # ── MENÚ ─────────────────────────────────────────────────────────────────
    def _crear_pantalla_menu(self):
        frame = tk.Frame(self.container, bg=BG_DARK)
        frame.grid(row=0, column=0, sticky="nsew")
        self.frames["Menu"] = frame

        # Top bar
        topbar = tk.Frame(frame, bg=BG_CARD, height=54,
                          highlightthickness=1, highlightbackground=BORDER)
        topbar.pack(fill="x")
        topbar.pack_propagate(False)
        tk.Label(topbar, text="⚡ EndesaTeRoba", font=("Segoe UI", 13, "bold"),
                 bg=BG_CARD, fg=ACCENT).pack(side="left", padx=20, pady=14)
        self.btn_cerrar_sesion = tk.Button(
            topbar, text="Salir", bg=BG_CARD, fg=TEXT_SEC,
            font=FONT_SMALL, relief="flat", cursor="hand2",
            activebackground=ACCENT3, activeforeground=BG_DARK, bd=0)
        self.btn_cerrar_sesion.pack(side="right", padx=16)

        body = tk.Frame(frame, bg=BG_DARK)
        body.pack(fill="both", expand=True, padx=20, pady=20)

        # Bienvenida
        self.lbl_bienvenida = tk.Label(body, text="Bienvenido",
                                       font=FONT_TITLE, bg=BG_DARK, fg=TEXT_PRI, anchor="w")
        self.lbl_bienvenida.pack(anchor="w", pady=(0, 4))
        tk.Label(body, text="¿Qué quieres hacer hoy?",
                 font=FONT_BODY, bg=BG_DARK, fg=TEXT_SEC, anchor="w").pack(anchor="w", pady=(0, 20))

        # Tarjetas de navegación
        def nav_card(parent, icon, title, subtitle, btn_var_name, style):
            card = tk.Frame(parent, bg=BG_CARD, relief="flat",
                            highlightthickness=1, highlightbackground=BORDER,
                            cursor="hand2")
            card.pack(fill="x", pady=6)
            inner = tk.Frame(card, bg=BG_CARD)
            inner.pack(fill="x", padx=16, pady=14)

            left = tk.Frame(inner, bg=BG_CARD)
            left.pack(side="left", fill="both", expand=True)
            tk.Label(left, text=f"{icon}  {title}", font=FONT_H3,
                     bg=BG_CARD, fg=TEXT_PRI, anchor="w").pack(anchor="w")
            tk.Label(left, text=subtitle, font=FONT_SMALL,
                     bg=BG_CARD, fg=TEXT_SEC, anchor="w").pack(anchor="w", pady=(2, 0))

            colors = {"primary": ACCENT, "success": ACCENT2,
                      "warning": ACCENT_WARN, "info": ACCENT4}
            accent = colors.get(style, ACCENT)
            btn = tk.Button(inner, text="→", bg=accent, fg=BG_DARK,
                            font=("Segoe UI", 12, "bold"), relief="flat",
                            cursor="hand2", width=3, bd=0,
                            activebackground=_lighten(accent))
            btn.pack(side="right", padx=(10, 0))
            setattr(self, btn_var_name, btn)

            # Hover effect on card
            def on_enter(e):
                card.config(highlightbackground=accent)
            def on_leave(e):
                card.config(highlightbackground=BORDER)
            for w in [card, inner, left]:
                w.bind("<Enter>", on_enter)
                w.bind("<Leave>", on_leave)
            return card

        nav_card(body, "📝", "Registrar aparatos",
                 "Añade y gestiona tus electrodomésticos",
                 "btn_ir_registro", "primary")
        nav_card(body, "📊", "Ver gráfica de consumo",
                 "Desglose horario por aparato",
                 "btn_ir_graficas", "success")
        nav_card(body, "💡", "Estadísticas y costes",
                 "Consumo, coste en € y huella de CO₂",
                 "btn_ir_estadisticas", "warning")
        nav_card(body, "⚙️", "Configuración",
                 "Precio kWh, factor CO₂ y más",
                 "btn_ir_config", "info")

        # Resumen rápido (se rellena desde el presenter)
        sep = tk.Frame(body, bg=BORDER, height=1)
        sep.pack(fill="x", pady=(10, 8))
        self.lbl_resumen_menu = tk.Label(body, text="",
                                         font=FONT_SMALL, bg=BG_DARK,
                                         fg=TEXT_SEC, justify="left", anchor="w")
        self.lbl_resumen_menu.pack(anchor="w")

    # ── REGISTRO ─────────────────────────────────────────────────────────────
    def _crear_pantalla_registro(self):
        frame = tk.Frame(self.container, bg=BG_DARK)
        frame.grid(row=0, column=0, sticky="nsew")
        self.frames["Registro"] = frame

        # Top bar
        topbar = tk.Frame(frame, bg=BG_CARD, height=54,
                          highlightthickness=1, highlightbackground=BORDER)
        topbar.pack(fill="x")
        topbar.pack_propagate(False)
        self.btn_volver_menu = tk.Button(
            topbar, text="← Menú", bg=BG_CARD, fg=ACCENT,
            font=FONT_SMALL, relief="flat", cursor="hand2", bd=0,
            activebackground=BG_INPUT)
        self.btn_volver_menu.pack(side="left", padx=16)
        tk.Label(topbar, text="Registrar aparatos", font=FONT_H3,
                 bg=BG_CARD, fg=TEXT_PRI).pack(side="left", pady=14)

        body = tk.Frame(frame, bg=BG_DARK)
        body.pack(fill="both", expand=True, padx=16, pady=10)

        # Formulario
        form_card = tk.Frame(body, bg=BG_CARD, relief="flat",
                             highlightthickness=1, highlightbackground=BORDER)
        form_card.pack(fill="x", pady=(0, 10))
        form = tk.Frame(form_card, bg=BG_CARD)
        form.pack(fill="x", padx=16, pady=14)

        def field(parent, label_text):
            tk.Label(parent, text=label_text, font=FONT_SMALL,
                     bg=BG_CARD, fg=TEXT_SEC, anchor="w").pack(anchor="w")
            e = styled_entry(parent, width=38)
            e.pack(pady=(2, 10), fill="x")
            return e

        self.entry_nombre  = field(form, "Nombre del aparato")
        self.entry_potencia = field(form, "Potencia (Watts)")
        self.entry_horas   = field(form, "Horas de uso, separadas por coma  (ej: 7,8,20,21) o (ej: 7-9,20-22)")  # Se procesará en el presenter

        tk.Label(form, text="Categoría", font=FONT_SMALL,
                 bg=BG_CARD, fg=TEXT_SEC, anchor="w").pack(anchor="w")
        self.combo_categoria = ttk.Combobox(
            form, values=["Cocina", "Climatización", "Entretenimiento",
                          "Iluminación", "Lavado", "Otro"],
            state="readonly", style="Dark.TCombobox", font=FONT_BODY, width=36)
        self.combo_categoria.set("Otro")
        self.combo_categoria.pack(pady=(2, 10), fill="x")

        self.btn_anadir = styled_button(form, "➕  Añadir aparato",
                                        style="primary", width=28, pady=8)
        self.btn_anadir.pack(fill="x", pady=(4, 0))

        # Lista
        tk.Label(body, text="Aparatos registrados", font=FONT_H3,
                 bg=BG_DARK, fg=TEXT_PRI, anchor="w").pack(anchor="w", pady=(4, 4))

        list_card = tk.Frame(body, bg=BG_CARD, relief="flat",
                             highlightthickness=1, highlightbackground=BORDER)
        list_card.pack(fill="both", expand=True)

        scrollbar = tk.Scrollbar(list_card, bg=BG_CARD, troughcolor=BG_CARD,
                                 activebackground=ACCENT, relief="flat")
        scrollbar.pack(side="right", fill="y")
        self.lista_visual = tk.Listbox(
            list_card, bg=BG_CARD, fg=TEXT_PRI,
            selectbackground=ACCENT, selectforeground=BG_DARK,
            font=FONT_MONO, relief="flat", bd=0,
            yscrollcommand=scrollbar.set, activestyle="none",
            highlightthickness=0)
        self.lista_visual.pack(fill="both", expand=True, padx=6, pady=6)
        scrollbar.config(command=self.lista_visual.yview)

        # Botón eliminar seleccionado
        self.btn_eliminar = styled_button(body, "🗑  Eliminar seleccionado",
                                          style="danger", width=28, pady=6)
        self.btn_eliminar.pack(fill="x", pady=(8, 0))

    # ── ESTADÍSTICAS ─────────────────────────────────────────────────────────
    def _crear_pantalla_estadisticas(self):
        frame = tk.Frame(self.container, bg=BG_DARK)
        frame.grid(row=0, column=0, sticky="nsew")
        self.frames["Estadisticas"] = frame

        topbar = tk.Frame(frame, bg=BG_CARD, height=54,
                          highlightthickness=1, highlightbackground=BORDER)
        topbar.pack(fill="x")
        topbar.pack_propagate(False)
        self.btn_volver_menu_stats = tk.Button(
            topbar, text="← Menú", bg=BG_CARD, fg=ACCENT,
            font=FONT_SMALL, relief="flat", cursor="hand2", bd=0,
            activebackground=BG_INPUT)
        self.btn_volver_menu_stats.pack(side="left", padx=16)
        tk.Label(topbar, text="Estadísticas y costes", font=FONT_H3,
                 bg=BG_CARD, fg=TEXT_PRI).pack(side="left", pady=14)

        self.stats_body = tk.Frame(frame, bg=BG_DARK)
        self.stats_body.pack(fill="both", expand=True, padx=16, pady=10)

        self.lbl_stats_placeholder = tk.Label(
            self.stats_body,
            text="📊  Añade aparatos para ver estadísticas",
            font=FONT_H2, bg=BG_DARK, fg=TEXT_MUTED)
        self.lbl_stats_placeholder.pack(expand=True)

    # ── CONFIGURACIÓN ────────────────────────────────────────────────────────
    def _crear_pantalla_config(self):
        frame = tk.Frame(self.container, bg=BG_DARK)
        frame.grid(row=0, column=0, sticky="nsew")
        self.frames["Config"] = frame

        topbar = tk.Frame(frame, bg=BG_CARD, height=54,
                          highlightthickness=1, highlightbackground=BORDER)
        topbar.pack(fill="x")
        topbar.pack_propagate(False)
        self.btn_volver_menu_config = tk.Button(
            topbar, text="← Menú", bg=BG_CARD, fg=ACCENT,
            font=FONT_SMALL, relief="flat", cursor="hand2", bd=0,
            activebackground=BG_INPUT)
        self.btn_volver_menu_config.pack(side="left", padx=16)
        tk.Label(topbar, text="Configuración", font=FONT_H3,
                 bg=BG_CARD, fg=TEXT_PRI).pack(side="left", pady=14)

        body = tk.Frame(frame, bg=BG_DARK)
        body.pack(fill="both", expand=True, padx=16, pady=16)

        card = tk.Frame(body, bg=BG_CARD, relief="flat",
                        highlightthickness=1, highlightbackground=BORDER)
        card.pack(fill="x", pady=(0, 10))
        inner = tk.Frame(card, bg=BG_CARD)
        inner.pack(fill="x", padx=16, pady=16)

        def cfg_field(parent, label, default):
            tk.Label(parent, text=label, font=FONT_SMALL,
                     bg=BG_CARD, fg=TEXT_SEC, anchor="w").pack(anchor="w")
            e = styled_entry(parent, width=36)
            e.insert(0, default)
            e.pack(pady=(2, 12), fill="x")
            return e

        self.entry_precio_kwh  = cfg_field(inner, "Precio de la electricidad (€/kWh)", "0.15")
        self.entry_factor_co2  = cfg_field(inner, "Factor de emisión CO₂ (kg/kWh)", "0.25")
        self.entry_nombre_hogar = cfg_field(inner, "Nombre del hogar", "Mi Hogar")

        self.btn_guardar_config = styled_button(inner, "💾  Guardar configuración",
                                                style="success", width=28, pady=8)
        self.btn_guardar_config.pack(fill="x")

        self.lbl_config_ok = tk.Label(body, text="", font=FONT_SMALL,
                                       bg=BG_DARK, fg=ACCENT2)
        self.lbl_config_ok.pack(anchor="w", pady=(6, 0))

        # Info card
        info = tk.Frame(body, bg=BG_CARD, relief="flat",
                        highlightthickness=1, highlightbackground=BORDER)
        info.pack(fill="x", pady=(10, 0))
        tk.Label(info, text="ℹ️  Información",
                 font=FONT_H3, bg=BG_CARD, fg=ACCENT, anchor="w").pack(anchor="w", padx=16, pady=(12, 4))
        msg = ("Los datos se guardan automáticamente en 'datos_hogar.json'.\n"
               "El precio medio en España (2024) es ~0.15 €/kWh.\n"
               "El factor CO₂ medio de la red eléctrica española es ~0.25 kg/kWh.")
        tk.Label(info, text=msg, font=FONT_SMALL, bg=BG_CARD,
                 fg=TEXT_SEC, justify="left", anchor="w", wraplength=430).pack(
            anchor="w", padx=16, pady=(0, 12))

    # ── MÉTODOS DE DATOS ─────────────────────────────────────────────────────
    def obtener_credenciales(self):
        return self.entry_usuario.get().strip(), self.entry_password.get()

    def limpiar_login(self):
        self.entry_usuario.delete(0, tk.END)
        self.entry_password.delete(0, tk.END)

    def obtener_datos_formulario(self):
        return {
            "nombre":    self.entry_nombre.get().strip(),
            "potencia":  self.entry_potencia.get().strip(),
            "horas_texto": self.entry_horas.get().strip(),
            "categoria": self.combo_categoria.get(),
        }

    def limpiar_formulario(self):
        for e in [self.entry_nombre, self.entry_potencia, self.entry_horas]:
            e.delete(0, tk.END)
        self.combo_categoria.set("Otro")

    def anadir_a_lista_visual(self, texto):
        self.lista_visual.insert(tk.END, f"  {texto}")

    def mostrar_alerta(self, titulo, mensaje):
        messagebox.showinfo(titulo, mensaje)

    def mostrar_alerta_error(self, titulo, mensaje):
        messagebox.showerror(titulo, mensaje)

    def obtener_config(self):
        return {
            "precio_kwh":   self.entry_precio_kwh.get().strip(),
            "factor_co2":   self.entry_factor_co2.get().strip(),
            "nombre_hogar": self.entry_nombre_hogar.get().strip(),
        }

    def set_config(self, config):
        for entry, key, default in [
            (self.entry_precio_kwh, "precio_kwh", "0.15"),
            (self.entry_factor_co2, "factor_co2", "0.25"),
            (self.entry_nombre_hogar, "nombre_hogar", "Mi Hogar"),
        ]:
            entry.delete(0, tk.END)
            entry.insert(0, str(config.get(key, default)))

    def actualizar_resumen_menu(self, texto):
        self.lbl_resumen_menu.config(text=texto)

    def actualizar_bienvenida(self, nombre_hogar):
        self.lbl_bienvenida.config(text=f"Hola, {nombre_hogar} 👋")

    # ── PANTALLA ESTADÍSTICAS (dinámica) ─────────────────────────────────────
    def mostrar_estadisticas(self, stats):
        """stats = dict con datos calculados por el presenter"""
        # Limpiar body
        for w in self.stats_body.winfo_children():
            w.destroy()

        def stat_card(parent, icon, label, value, color, sub=""):
            c = tk.Frame(parent, bg=BG_CARD, relief="flat",
                         highlightthickness=1, highlightbackground=BORDER)
            c.pack(fill="x", pady=4)
            inner = tk.Frame(c, bg=BG_CARD)
            inner.pack(fill="x", padx=14, pady=10)
            tk.Label(inner, text=icon, font=("Segoe UI Emoji", 18),
                     bg=BG_CARD, fg=color).pack(side="left", padx=(0, 12))
            right = tk.Frame(inner, bg=BG_CARD)
            right.pack(side="left", fill="both", expand=True)
            tk.Label(right, text=label, font=FONT_SMALL,
                     bg=BG_CARD, fg=TEXT_SEC, anchor="w").pack(anchor="w")
            tk.Label(right, text=value, font=("Segoe UI", 14, "bold"),
                     bg=BG_CARD, fg=color, anchor="w").pack(anchor="w")
            if sub:
                tk.Label(right, text=sub, font=FONT_SMALL,
                         bg=BG_CARD, fg=TEXT_MUTED, anchor="w").pack(anchor="w")

        stat_card(self.stats_body, "⚡", "Consumo diario total",
                  f"{stats['consumo_diario']:.2f} kWh", ACCENT)
        stat_card(self.stats_body, "💶", "Coste diario estimado",
                  f"{stats['coste_diario']:.2f} €", ACCENT2,
                  f"≈ {stats['coste_mensual']:.1f} € / mes  ·  {stats['coste_anual']:.0f} € / año")
        stat_card(self.stats_body, "🌿", "Emisiones CO₂ hoy",
                  f"{stats['co2_diario']:.3f} kg CO₂", ACCENT2,
                  f"≈ {stats['co2_mensual']:.1f} kg / mes")
        stat_card(self.stats_body, "🔌", "Aparatos registrados",
                  str(stats["num_aparatos"]), ACCENT4)

        # Top consumidores
        sep = tk.Frame(self.stats_body, bg=BORDER, height=1)
        sep.pack(fill="x", pady=(8, 6))
        tk.Label(self.stats_body, text="Top consumidores",
                 font=FONT_H3, bg=BG_DARK, fg=TEXT_PRI, anchor="w").pack(anchor="w")

        for rank, (nombre, kwh, pct) in enumerate(stats["top_consumidores"], 1):
            row = tk.Frame(self.stats_body, bg=BG_DARK)
            row.pack(fill="x", pady=2)
            tk.Label(row, text=f"{rank}.", font=FONT_SMALL,
                     bg=BG_DARK, fg=TEXT_MUTED, width=3).pack(side="left")
            tk.Label(row, text=nombre, font=FONT_BODY,
                     bg=BG_DARK, fg=TEXT_PRI).pack(side="left")
            # Barra de progreso simple
            bar_bg = tk.Frame(row, bg=BG_INPUT, height=6, width=140)
            bar_bg.pack(side="left", padx=10)
            bar_bg.pack_propagate(False)
            bar_fill = tk.Frame(bar_bg, bg=ACCENT, height=6,
                                width=int(140 * pct / 100))
            bar_fill.pack(side="left", fill="y")
            tk.Label(row, text=f"{kwh:.2f} kWh  ({pct:.0f}%)",
                     font=FONT_SMALL, bg=BG_DARK, fg=TEXT_SEC).pack(side="left")

        # Recomendaciones
        if stats.get("recomendaciones"):
            sep2 = tk.Frame(self.stats_body, bg=BORDER, height=1)
            sep2.pack(fill="x", pady=(8, 6))
            tk.Label(self.stats_body, text="Recomendaciones",
                     font=FONT_H3, bg=BG_DARK, fg=ACCENT_WARN, anchor="w").pack(anchor="w")
            for rec in stats["recomendaciones"]:
                tk.Label(self.stats_body, text=rec, font=FONT_SMALL,
                         bg=BG_DARK, fg=TEXT_SEC, anchor="w",
                         wraplength=460, justify="left").pack(anchor="w", pady=1)

    # ── GRÁFICA ──────────────────────────────────────────────────────────────
    def mostrar_grafica_independiente(self, nombres_lista, curvas_lista):
        try:
            import matplotlib
            matplotlib.use("TkAgg")
            import matplotlib.pyplot as plt
            import matplotlib.patches as mpatches
            from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
        except ImportError:
            self.mostrar_alerta_error(
                "Dependencia faltante",
                "La funcionalidad de gráficos requiere el paquete matplotlib.\n"
                "Instala matplotlib con: pip install matplotlib"
            )
            return
        except Exception as exc:
            self.mostrar_alerta_error(
                "Error al cargar gráficos",
                f"No se pudo inicializar la librería de gráficos: {exc}"
            )
            return

        win = tk.Toplevel(self.root)
        win.title("📊 Desglose de consumo horario")
        win.geometry("860x520")
        win.configure(bg=BG_DARK)

        fig, ax = plt.subplots(figsize=(10, 5))
        fig.patch.set_facecolor(BG_DARK)
        ax.set_facecolor(BG_CARD)

        horas = list(range(24))
        alturas_base = [0] * 24
        patches = []

        for nombre, curva in zip(nombres_lista, curvas_lista):
            cat_color = None
            # Intentamos obtener color por categoría desde la lista visual
            color = cat_color or ACCENT
            bars = ax.bar(horas, curva, label=nombre, bottom=alturas_base,
                          alpha=0.88, edgecolor=BG_DARK, linewidth=0.4)
            patches.append(mpatches.Patch(label=nombre))
            alturas_base = [alturas_base[i] + curva[i] for i in range(24)]

        ax.set_title("Desglose de Consumo Horario por Aparato",
                     fontsize=13, fontweight="bold", color=TEXT_PRI, pad=12)
        ax.set_xlabel("Hora del día", fontsize=10, color=TEXT_SEC)
        ax.set_ylabel("Consumo (kWh)", fontsize=10, color=TEXT_SEC)
        ax.tick_params(colors=TEXT_SEC)
        ax.set_xticks(horas)
        ax.grid(True, axis="y", linestyle="--", alpha=0.25, color=TEXT_MUTED)
        ax.xaxis.grid(False)
        for spine in ax.spines.values():
            spine.set_edgecolor(BORDER)

        legend = ax.legend(loc="upper left", bbox_to_anchor=(1, 1),
                           fontsize=9, framealpha=0.15,
                           labelcolor=TEXT_PRI, facecolor=BG_CARD,
                           edgecolor=BORDER)

        plt.tight_layout()

        canvas = FigureCanvasTkAgg(fig, master=win)
        canvas.draw()
        canvas.get_tk_widget().pack(fill="both", expand=True, padx=10, pady=10)

        tk.Button(win, text="Cerrar", bg=ACCENT3, fg=BG_DARK,
                  font=FONT_H3, relief="flat", cursor="hand2",
                  command=win.destroy).pack(pady=(0, 10))