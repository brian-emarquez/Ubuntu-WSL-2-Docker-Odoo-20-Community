# GPS Tracker con FastAPI 

---


## 1. Parámetros de ruta y de consulta
```python
@app.get("/vehiculos/{vehiculo_id}")        # de ruta → /vehiculos/5
def ver(vehiculo_id: int):
    return {"id": vehiculo_id}

@app.get("/vehiculos")                       # de consulta → /vehiculos?estado=activo
def listar(estado: str | None = None):
    return {"filtro": estado}
```
Si alguien manda `/vehiculos/abc`, FastAPI responde **422** automáticamente, porque espera un `int`.

## 2. Recibir datos (body) con Pydantic
```python
from pydantic import BaseModel, Field

class PosicionCrear(BaseModel):
    latitud: float = Field(ge=-90, le=90)
    longitud: float = Field(ge=-180, le=180)
    velocidad: float = 0

@app.post("/posiciones")
def registrar(datos: PosicionCrear):
    return datos
```
Pydantic valida el JSON. Por ejemplo, una latitud de 200 se rechaza sola.

## 3. Respuestas y códigos de estado
```python
from fastapi import HTTPException, status

@app.post("/vehiculos", status_code=status.HTTP_201_CREATED, response_model=VehiculoSalida)
def crear(...):
    ...
    raise HTTPException(status_code=404, detail="No encontrado")
```
`response_model` define **qué campos salen**. Sirve para no exponer datos de más.

## 4. Dependencias (`Depends`)
Sirven para reutilizar lógica: la conexión a la BD, el usuario logueado, etc.
```python
def get_db():
    db = SessionLocal()
    try:
        yield db          # se usa durante la petición
    finally:
        db.close()        # se cierra al terminar

@app.get("/vehiculos")
def listar(db: Session = Depends(get_db)):
    ...
```

## 5 Routers (dividir el proyecto en módulos)
```python
# routers/vehiculos.py
router = APIRouter(prefix="/vehiculos", tags=["Vehículos"])

# main.py
app.include_router(vehiculos.router)
```

## Resumen rápido 🧠
| Concepto | Para qué sirve |
|---|---|
| `@app.get/post/patch/delete` | Definir endpoints |
| Type hints (`int`, `str`) | Validar parámetros |
| `BaseModel` (Pydantic) | Validar el JSON que entra y el que sale |
| `HTTPException` | Devolver errores |
| `Depends` | Inyectar BD, auth, etc. |
| `APIRouter` | Separar el proyecto en módulos |
| `/docs` | Documentación y pruebas automáticas |

---

#  GPS 🛰️

- Registra **vehículos** (placa, conductor, estado).
- Recibe **posiciones GPS** enviadas por el carro o por el celular del conductor.
- Muestra la **última ubicación** de cada unidad.
- Devuelve el **historial de ruta**, con filtro por fechas.
- Incluye un **mapa en vivo** (Leaflet + OpenStreetMap) que se actualiza cada 5 segundos.
- Incluye un **simulador** de 3 carros moviéndose por Arequipa.

## Estructura
```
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

## Cómo correrlo (en Ubuntu WSL o cualquier terminal)
```bash
cd gps-tracker
python3 -m venv venv
source venv/bin/activate          # en Windows CMD: venv\Scripts\activate
pip install -r requirements.txt

uvicorn app.main:app --reload
```

Luego abre:
- 📘 **Documentación / pruebas:** http://localhost:8000/docs
- 🗺️ **Mapa en vivo:** http://localhost:8000/mapa/

Para ver carros moviéndose, abre **otra terminal** (con el venv activado) y ejecuta:
```bash
python simulador.py
```

## Endpoints
| Método | Ruta | Qué hace |
|---|---|---|
| POST | `/vehiculos` | Registrar un vehículo |
| GET | `/vehiculos?estado=activo` | Listar vehículos |
| GET | `/vehiculos/{id}` | Ver un vehículo |
| PATCH | `/vehiculos/{id}` | Cambiar conductor o estado |
| DELETE | `/vehiculos/{id}` | Eliminar un vehículo |
| POST | `/vehiculos/{id}/posiciones` | **El GPS envía su ubicación** |
| GET | `/vehiculos/{id}/ruta?desde=&hasta=` | Historial del recorrido |
| GET | `/tracking/en-vivo` | Última posición de todas las unidades activas |

### Ejemplo: enviar una posición
```bash
curl -X POST http://localhost:8000/vehiculos/1/posiciones \
  -H "Content-Type: application/json" \
  -d '{"latitud": -16.3989, "longitud": -71.5350, "velocidad": 35}'
```

## Usar PostgreSQL en vez de SQLite
```bash
pip install "psycopg[binary]"
export DATABASE_URL="postgresql+psycopg://usuario:clave@localhost:5432/gps"
uvicorn app.main:app --reload
```

