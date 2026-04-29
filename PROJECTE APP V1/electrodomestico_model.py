# electrodomestico_model.py

CATEGORIAS = ["Cocina", "Climatización", "Entretenimiento", "Iluminación", "Lavado", "Otro"]

class ElectrodomesticoModel:
    def __init__(self, nombre, potencia_w, horas_activas, categoria="Otro", precio_kwh=0.15, factor_co2=0.25):
        self.nombre = nombre
        self.potencia_w = potencia_w
        self.horas_activas = horas_activas  # Lista de 24 booleanos (0 ó 1)
        self.categoria = categoria
        self.precio_kwh = precio_kwh        # €/kWh
        self.factor_co2 = factor_co2        # kg CO2/kWh

    def calcular_consumo_por_hora(self):
        """Retorna una lista con el consumo en kWh para cada una de las 24 horas del día"""
        return [(self.potencia_w / 1000) if activo else 0 for activo in self.horas_activas]

    def calcular_consumo_diario(self):
        return sum(self.calcular_consumo_por_hora())

    def calcular_coste_diario(self):
        return self.calcular_consumo_diario() * self.precio_kwh

    def calcular_coste_mensual(self):
        return self.calcular_coste_diario() * 30

    def calcular_co2_diario(self):
        return self.calcular_consumo_diario() * self.factor_co2

    def to_dict(self):
        return {
            "nombre": self.nombre,
            "potencia_w": self.potencia_w,
            "horas_activas": self.horas_activas,
            "categoria": self.categoria,
            "precio_kwh": self.precio_kwh,
            "factor_co2": self.factor_co2,
        }

    @classmethod
    def from_dict(cls, d):
        return cls(
            nombre=d["nombre"],
            potencia_w=d["potencia_w"],
            horas_activas=d["horas_activas"],
            categoria=d.get("categoria", "Otro"),
            precio_kwh=d.get("precio_kwh", 0.15),
            factor_co2=d.get("factor_co2", 0.25),
        )