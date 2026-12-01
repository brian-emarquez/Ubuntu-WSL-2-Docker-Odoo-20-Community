"""Simula 3 carros moviéndose por Arequipa y enviando su GPS a la API.

Uso (con la API corriendo):
    python simulador.py
"""
import random
import time

import httpx

API = "http://localhost:8000"
UNIDADES = [
    ("V1A-101", "Juan Pérez"),
    ("V1B-202", "María Quispe"),
    ("V1C-303", "Carlos Mamani"),
]
CENTRO = (-16.3989, -71.5350)  # Plaza de Armas de Arequipa


def asegurar_vehiculos(cliente: httpx.Client) -> list[dict]:
    existentes = {v["placa"]: v for v in cliente.get(f"{API}/vehiculos").json()}
    vehiculos = []
    for placa, conductor in UNIDADES:
        if placa in existentes:
            vehiculos.append(existentes[placa])
        else:
            r = cliente.post(f"{API}/vehiculos", json={"placa": placa, "conductor": conductor})
            r.raise_for_status()
            vehiculos.append(r.json())
    return vehiculos


def main():
    with httpx.Client(timeout=5) as cliente:
        vehiculos = asegurar_vehiculos(cliente)
        # Cada carro arranca en un punto cercano al centro
        pos = {
            v["id"]: [CENTRO[0] + random.uniform(-0.01, 0.01), CENTRO[1] + random.uniform(-0.01, 0.01)]
            for v in vehiculos
        }
        print("Enviando posiciones... (Ctrl+C para detener)")
        while True:
            for v in vehiculos:
                lat, lon = pos[v["id"]]
                lat += random.uniform(-0.0008, 0.0008)
                lon += random.uniform(-0.0008, 0.0008)
                pos[v["id"]] = [lat, lon]
                datos = {"latitud": lat, "longitud": lon, "velocidad": round(random.uniform(0, 60), 1)}
                cliente.post(f"{API}/vehiculos/{v['id']}/posiciones", json=datos)
                print(f"{v['placa']}: {lat:.5f}, {lon:.5f}  {datos['velocidad']} km/h")
            time.sleep(3)


if __name__ == "__main__":
    main()
