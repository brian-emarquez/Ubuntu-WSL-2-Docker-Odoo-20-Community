# Productos No Aptos para Venta — Odoo 20

Módulo de Odoo 20 para registrar productos que no pueden venderse (para reparar, no aptos, merma parcial o deterioro total) y pasarlos por un flujo de aprobación con valorización de la pérdida.

## Funcionalidades

- Registro con referencia automática (`PNA/<año>/0001`).
- Clasificación: *Para reparar*, *No apto para venta*, *Merma parcial*, *Deterioro total*.
- Cálculo del valor de pérdida (`cantidad × costo unitario`); el costo se toma del producto y puede editarse.
- Flujo de estados:

  ```
  Borrador → Pendiente de aprobación → Aprobado → Reparado / Destruido
                                    ↘ Rechazado → Borrador
  ```

- Registra quién aprueba, con seguimiento de cambios y chatter (`mail.thread`).
- Vistas de lista, formulario y búsqueda con filtros y agrupaciones.
- Solo se pueden eliminar registros en estado Borrador.

## Estructura

```
.
├── docker-compose.yml          # Odoo 20 + PostgreSQL 16
└── addons/
    └── productos_no_aptos/
        ├── __manifest__.py
        ├── __init__.py
        ├── data/secuencia.xml
        ├── models/producto_no_apto.py
        ├── security/ir.access.csv   # formato nuevo de permisos de Odoo 20
        └── views/producto_no_apto_views.xml
```

## Requisitos

- Docker y Docker Compose (probado en WSL 2 con Ubuntu en Windows 11).

## Instalación

```bash
git clone https://github.com/brian-emarquez/Productos-no-Aptos.git
cd Productos-no-Aptos
docker compose up -d
```

1. Abre <http://localhost:8069> y crea una base de datos.
2. Activa el modo desarrollador (`?debug=1`).
3. Ve a **Aplicaciones → Actualizar lista de aplicaciones**.
4. Busca **Productos No Aptos para Venta** e instálalo.

También se puede instalar por consola (cambia `odoo20` por el nombre de tu base):

```bash
docker compose exec odoo odoo -d odoo20 --db_host=db --db_user=odoo --db_password=odoo \
  -i productos_no_aptos --stop-after-init --http-port=8070
docker compose restart odoo
```

## Comandos útiles

```bash
docker compose up -d            # Levantar en segundo plano
docker compose ps               # Estado de los contenedores
docker compose logs -f odoo     # Logs de Odoo (Ctrl+C para salir)
docker compose restart odoo     # Reiniciar solo Odoo (tras cambiar código Python)
docker compose down             # Detener sin borrar datos
docker compose down -v          # Detener y borrar los volúmenes (borra la base de datos)
```

Después de modificar el módulo: reinicia Odoo y pulsa **Actualizar** en el módulo desde Aplicaciones, o usa el comando `actualizar` (abajo).

## Comando `actualizar` (reiniciar + actualizar en un paso)

Detiene Odoo, actualiza los módulos de `./addons` en la base `odoo20` y vuelve a iniciar Odoo.

```bash
./actualizar.sh                       # WSL / Linux: todos los módulos de ./addons
./actualizar.sh productos_no_aptos    # solo un módulo (varios separados por coma)
DB=otra_base ./actualizar.sh          # otra base de datos
```

```powershell
.\actualizar.ps1                       # Windows PowerShell (ejecuta actualizar.sh dentro de WSL)
.\actualizar.ps1 productos_no_aptos -Db otra_base
```

Para tenerlo como una sola palabra en PowerShell, ejecuta una vez:

```powershell
powershell -ExecutionPolicy Bypass -File \\wsl.localhost\Ubuntu\home\brian\odoo20\instalar-comando.ps1
```

Luego, en cualquier ventana nueva de PowerShell, escribe `actualizar`. En WSL puedes añadir `alias actualizar='~/odoo20/actualizar.sh'` a `~/.bashrc`.

> Las credenciales de `docker-compose.yml` (`odoo`/`odoo`) son solo para desarrollo local.

## Licencia

LGPL-3
