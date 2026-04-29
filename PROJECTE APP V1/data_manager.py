# data_manager.py
import json
import os
from electrodomestico_model import ElectrodomesticoModel

DATA_FILE = "datos_hogar.json"

def guardar_datos(lista_electros, config):
    data = {
        "config": config,
        "electrodomesticos": [e.to_dict() for e in lista_electros]
    }
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

def cargar_datos():
    if not os.path.exists(DATA_FILE):
        return [], {"precio_kwh": 0.15, "factor_co2": 0.25, "nombre_hogar": "Mi Hogar"}
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        data = json.load(f)
    electros = [ElectrodomesticoModel.from_dict(d) for d in data.get("electrodomesticos", [])]
    config = data.get("config", {"precio_kwh": 0.15, "factor_co2": 0.25, "nombre_hogar": "Mi Hogar"})
    return electros, config