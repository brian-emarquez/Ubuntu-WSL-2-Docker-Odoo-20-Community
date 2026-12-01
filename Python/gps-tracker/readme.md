## GPS

- Registra vehículos (placa, conductor, estado).
- Recibe posiciones GPS enviadas por el carro o por el celular del conductor.
- Muestra la última ubicación de cada unidad.
- Devuelve el historial de ruta, con filtro por fechas.
- Incluye un mapa en vivo (Leaflet + OpenStreetMap) que se actualiza cada 5 segundos.
- Incluye un simulador de 3 carros moviéndose por Arequipa.

## Estructura

```bash
gps-tracker/
├── app/
│   ├── main.py            # arranque de la app
│   ├── database.py        # conexión a la BD (SQLite / PostgreSQL)
│   ├── models.py          # tablas: Vehiculo, Posicion
│   ├── schemas.py         # validaciones Pydantic
│   └── routers/
│       ├── vehiculos.py   # CRUD de vehículos
│       └── tracking.py    # posiciones, en vivo, ruta
├── static/index.html      # mapa en vivo
├── simulador.py           # carros falsos enviando GPS
└── requirements.txt
```

## Init

```bash
cd gps-tracker
python3 -m venv venv
source venv/bin/activate          
# venv\Scripts\activate    |    en Windows CMD: # 
# Windows (PowerShell):    |    .\venv\Scripts\Activate.ps1
# Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser

pip install -r requirements.txt

uvicorn app.main:app --reload
```

