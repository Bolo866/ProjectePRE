# app_presenter.py
from electrodomestico_model import ElectrodomesticoModel
from data_manager import guardar_datos, cargar_datos

# Credenciales demo (en un proyecto real irían en BD encriptada)
USUARIOS = {"admin": "1234", "usuario": "casa"}


class AppPresenter:
    def __init__(self, view, model_class):
        self.view = view
        self.model_class = model_class
        self.lista_electros = []
        self.config = {"precio_kwh": 0.15, "factor_co2": 0.25, "nombre_hogar": "Mi Hogar"}

        # Cargar datos persistidos
        self._cargar_sesion()

        # Mostrar Login al inicio
        self.view.mostrar_pantalla("Login")
        self._conectar_eventos()

    # ── Persistencia ──────────────────────────────────────────────────────────
    # def _cargar_sesion(self):
    #     self.lista_electros, self.config = cargar_datos()
    #     self.view.set_config(self.config)
    def _cargar_sesion(self):
        self.lista_electros, self.config = cargar_datos()
        self.view.set_config(self.config)
        # ESTO FALTA: Llenar la lista de la pantalla con los datos cargados
        self._recargar_lista_visual()

    def _guardar(self):
        guardar_datos(self.lista_electros, self.config)

    # ── Eventos ───────────────────────────────────────────────────────────────
    def _conectar_eventos(self):
        # Login
        self.view.btn_login.config(command=self.verificar_login)

        # Menú
        self.view.btn_ir_registro.config(command=lambda: self.view.mostrar_pantalla("Registro"))
        self.view.btn_ir_graficas.config(command=self.on_generar_grafica_click)
        self.view.btn_ir_estadisticas.config(command=self.on_ver_estadisticas_click)
        self.view.btn_ir_config.config(command=lambda: self.view.mostrar_pantalla("Config"))
        self.view.btn_cerrar_sesion.config(command=self.cerrar_sesion)

        # Registro
        self.view.btn_anadir.config(command=self.on_anadir_click)
        self.view.btn_eliminar.config(command=self.on_eliminar_click)
        self.view.btn_volver_menu.config(command=self._ir_menu)

        # Estadísticas
        self.view.btn_volver_menu_stats.config(command=self._ir_menu)

        # Config
        self.view.btn_volver_menu_config.config(command=self._ir_menu)
        self.view.btn_guardar_config.config(command=self.on_guardar_config_click)

    def _ir_menu(self):
        self._actualizar_resumen_menu()
        self.view.mostrar_pantalla("Menu")

    def _actualizar_resumen_menu(self):
        n = len(self.lista_electros)
        if n == 0:
            self.view.actualizar_resumen_menu("No hay aparatos registrados aún.")
            return
        consumo = sum(e.calcular_consumo_diario() for e in self.lista_electros)
        coste   = sum(e.calcular_coste_diario()   for e in self.lista_electros)
        co2     = sum(e.calcular_co2_diario()      for e in self.lista_electros)
        self.view.actualizar_resumen_menu(
            f"🔌  {n} aparatos  ·  ⚡ {consumo:.2f} kWh/día  ·  "
            f"💶 {coste:.2f} €/día  ·  🌿 {co2:.3f} kg CO₂/día"
        )

    # ── Login / Sesión ────────────────────────────────────────────────────────
    def verificar_login(self):
        usuario, password = self.view.obtener_credenciales()
        if USUARIOS.get(usuario) == password:
            self.view.limpiar_login()
            self.view.actualizar_bienvenida(self.config.get("nombre_hogar", "Mi Hogar"))
            self._actualizar_resumen_menu()
            self.view.mostrar_pantalla("Menu")
        else:
            self.view.mostrar_alerta_error("Acceso denegado", "Usuario o contraseña incorrectos.")

    def cerrar_sesion(self):
        self._guardar()
        self.view.mostrar_pantalla("Login")

    # ── Registro de aparatos ──────────────────────────────────────────────────
    def on_anadir_click(self):
        datos = self.view.obtener_datos_formulario()

        # 1. Validaciones de seguridad
        if not datos["nombre"]:
            self.view.mostrar_alerta_error("Campo vacío", "El nombre del aparato no puede estar vacío.")
            return

        try:
            potencia = float(datos["potencia"])
            if potencia <= 0:
                raise ValueError
        except ValueError:
            self.view.mostrar_alerta_error("Error", "Introduce una potencia válida en Watts (número positivo).")
            return

        # 2. Procesamiento de horas
        horas_lista = []
        if datos["horas_texto"]:
            for tok in datos["horas_texto"].split(","):
                tok = tok.strip()
                if tok.isdigit() and 0 <= int(tok) <= 23:
                    horas_lista.append(int(tok))
        horas_activas = [1 if i in horas_lista else 0 for i in range(24)]

        # 3. Creación del nuevo modelo
        nuevo = self.model_class(
            nombre=datos["nombre"],
            potencia_w=potencia,
            horas_activas=horas_activas,
            categoria=datos["categoria"],
            precio_kwh=self.config["precio_kwh"],
            factor_co2=self.config["factor_co2"],
        )

        # 4. ACTUALIZACIÓN Y PERSISTENCIA (Aquí está la solución)
        self.lista_electros.append(nuevo)
        
        # Guardamos en el archivo .json inmediatamente
        self._guardar()
        
        # Refrescamos la lista visual para que el usuario vea el cambio
        self._recargar_lista_visual()
        
        # Limpiamos los campos de texto de la interfaz
        self.view.limpiar_formulario()
    # def on_anadir_click(self):
    #     datos = self.view.obtener_datos_formulario()

    #     if not datos["nombre"]:
    #         self.view.mostrar_alerta_error("Campo vacío", "El nombre del aparato no puede estar vacío.")
    #         return

    #     try:
    #         potencia = float(datos["potencia"])
    #         if potencia <= 0:
    #             raise ValueError
    #     except ValueError:
    #         self.view.mostrar_alerta_error("Error", "Introduce una potencia válida en Watts (número positivo).")
    #         return

    #     # Parsear horas
    #     horas_lista = []
    #     if datos["horas_texto"]:
    #         for tok in datos["horas_texto"].split(","):
    #             tok = tok.strip()
    #             if tok.isdigit() and 0 <= int(tok) <= 23:
    #                 horas_lista.append(int(tok))
    #     horas_activas = [1 if i in horas_lista else 0 for i in range(24)]

    #     nuevo = self.model_class(
    #         nombre=datos["nombre"],
    #         potencia_w=potencia,
    #         horas_activas=horas_activas,
    #         categoria=datos["categoria"],
    #         precio_kwh=self.config["precio_kwh"],
    #         factor_co2=self.config["factor_co2"],
    #     )
    #     self.lista_electros.append(nuevo)
    #     horas_str = ", ".join(str(h) for h in horas_lista) if horas_lista else "ninguna"
    #     self.view.anadir_a_lista_visual(
    #         f"[{datos['categoria']}]  {datos['nombre']}  —  {potencia:.0f}W  |  horas: {horas_str}"
    #     )
    #     self.view.limpiar_formulario()
    #     self._guardar()

    # def on_eliminar_click(self):
    #     sel = self.view.lista_visual.curselection()
    #     if not sel:
    #         self.view.mostrar_alerta("Aviso", "Selecciona un aparato de la lista para eliminar.")
    #         return
    #     idx = sel[0]
    #     nombre = self.lista_electros[idx].nombre
    #     del self.lista_electros[idx]
    #     self.view.lista_visual.delete(idx)
    #     self._guardar()
    def on_eliminar_click(self):
        # 1. Obtener la selección de la lista en la interfaz
        sel = self.view.lista_visual.curselection()
        
        # 2. Verificar si hay algo seleccionado
        if not sel:
            self.view.mostrar_alerta("Aviso", "Selecciona un aparato de la lista para eliminar.")
            return
            
        # 3. Obtener el índice seleccionado
        idx = sel[0]
        
        # 4. ACTUALIZACIÓN Y PERSISTENCIA (Aquí está el cambio clave)
        # Borramos el objeto de la lista interna (memoria RAM)
        del self.lista_electros[idx]
        
        # Borramos el elemento de la lista visual (interfaz)
        self.view.lista_visual.delete(idx)
        
        # Guardamos el cambio en el archivo .json inmediatamente (disco duro)
        self._guardar()
        
        # Opcional: Actualizar el resumen del menú si vuelves atrás
        self._actualizar_resumen_menu()

    def _recargar_lista_visual(self):
        self.view.lista_visual.delete(0, "end")
        for e in self.lista_electros:
            horas = [i for i, a in enumerate(e.horas_activas) if a]
            horas_str = ", ".join(str(h) for h in horas) if horas else "ninguna"
            self.view.anadir_a_lista_visual(
                f"[{e.categoria}]  {e.nombre}  —  {e.potencia_w:.0f}W  |  horas: {horas_str}"
            )

    # ── Configuración ─────────────────────────────────────────────────────────
    def on_guardar_config_click(self):
        raw = self.view.obtener_config()
        try:
            precio = float(raw["precio_kwh"])
            co2    = float(raw["factor_co2"])
            if precio <= 0 or co2 <= 0:
                raise ValueError
        except ValueError:
            self.view.mostrar_alerta_error("Error", "Introduce valores numéricos positivos.")
            return

        self.config = {
            "precio_kwh":   precio,
            "factor_co2":   co2,
            "nombre_hogar": raw["nombre_hogar"] or "Mi Hogar",
        }
        # Actualizar precio y CO2 en todos los aparatos existentes
        for e in self.lista_electros:
            e.precio_kwh = precio
            e.factor_co2 = co2

        self._guardar()
        self.view.lbl_config_ok.config(text="✔  Configuración guardada correctamente.")
        self.view.actualizar_bienvenida(self.config["nombre_hogar"])

    # ── Estadísticas ──────────────────────────────────────────────────────────
    def on_ver_estadisticas_click(self):
        if not self.lista_electros:
            self.view.mostrar_alerta("Sin datos", "Añade aparatos primero para ver estadísticas.")
            return

        consumo_diario = sum(e.calcular_consumo_diario() for e in self.lista_electros)
        coste_diario   = sum(e.calcular_coste_diario()   for e in self.lista_electros)
        co2_diario     = sum(e.calcular_co2_diario()      for e in self.lista_electros)

        # Top consumidores
        ranking = sorted(self.lista_electros,
                         key=lambda e: e.calcular_consumo_diario(), reverse=True)
        top = []
        for e in ranking[:5]:
            kwh = e.calcular_consumo_diario()
            pct = (kwh / consumo_diario * 100) if consumo_diario > 0 else 0
            top.append((e.nombre, kwh, pct))

        # Recomendaciones
        recomendaciones = []
        curva_total = self._curva_total()
        media = consumo_diario / 24 if consumo_diario > 0 else 0
        horas_pico = [str(h) for h, v in enumerate(curva_total) if v > media * 1.5]
        if horas_pico:
            recomendaciones.append(
                f"⚠️  Picos de consumo detectados en las horas: {', '.join(horas_pico)}h.\n"
                "   → Considera mover aparatos de alto consumo fuera de este horario."
            )
        if coste_diario * 365 > 1000:
            recomendaciones.append(
                f"💡  Tu coste anual estimado es {coste_diario*365:.0f} €. "
                "Revisa aparatos de alta potencia (climatización, lavavajillas)."
            )
        if not recomendaciones:
            recomendaciones.append("✅  ¡Buen trabajo! No se detectan picos de consumo relevantes.")

        stats = {
            "consumo_diario":   consumo_diario,
            "coste_diario":     coste_diario,
            "coste_mensual":    coste_diario * 30,
            "coste_anual":      coste_diario * 365,
            "co2_diario":       co2_diario,
            "co2_mensual":      co2_diario * 30,
            "num_aparatos":     len(self.lista_electros),
            "top_consumidores": top,
            "recomendaciones":  recomendaciones,
        }
        self.view.mostrar_estadisticas(stats)
        self.view.mostrar_pantalla("Estadisticas")

    # ── Gráfica ───────────────────────────────────────────────────────────────
    def _curva_total(self):
        total = [0] * 24
        for e in self.lista_electros:
            for h, v in enumerate(e.calcular_consumo_por_hora()):
                total[h] += v
        return total

    def on_generar_grafica_click(self):
        if not self.lista_electros:
            self.view.mostrar_alerta("Sin datos", "No hay aparatos registrados para graficar.")
            return
        nombres = [e.nombre for e in self.lista_electros]
        curvas  = [e.calcular_consumo_por_hora() for e in self.lista_electros]
        self.view.mostrar_grafica_independiente(nombres, curvas)