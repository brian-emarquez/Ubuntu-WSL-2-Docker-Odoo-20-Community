# 🐧 Ubuntu (WSL 2) + 🐳 Docker + 🟣 Odoo 20 Community

Manual paso a paso, rápido y sencillo, para tener **Odoo 20 Community** corriendo en Windows usando **Ubuntu en WSL 2** y **Docker**.

---

## ✅ Requisitos

- Windows 10 (versión 2004 o superior) o Windows 11
- Conexión a internet
- Al menos 8 GB de RAM (recomendado)
- Virtualización activada en la BIOS (casi siempre ya viene activada)

---

## PARTE 1 — Instalar Ubuntu con WSL 2

### Paso 1. Abrir PowerShell como administrador
Clic derecho en el botón **Inicio** → **Terminal (Administrador)** o **Windows PowerShell (Administrador)**.

### Paso 2. Instalar WSL con Ubuntu
```powershell
wsl --install -d Ubuntu
```

### Paso 3. Reiniciar la PC
Cuando termine, **reinicia Windows**.

### Paso 4. Crear tu usuario de Ubuntu
Al reiniciar se abrirá Ubuntu solo (si no, búscalo en el menú Inicio como **Ubuntu**).
Te pedirá:
- **Usuario** (ej: `brian`) → en minúsculas, sin espacios
- **Contraseña** → al escribirla no se ve nada, es normal

### Paso 5. Verificar que estás en WSL 2
En PowerShell:
```powershell
wsl -l -v
```
Debe salir algo así:
```
  NAME      STATE     VERSION
* Ubuntu    Running   2
```
Si dice `1`, conviértelo a la versión 2:
```powershell
wsl --set-version Ubuntu 2
```

---

## PARTE 2 — Instalar Docker dentro de Ubuntu

> ⚠️ Desde aquí **todos los comandos van en la terminal de Ubuntu**, no en PowerShell.

### Paso 6. Actualizar Ubuntu
```bash
sudo apt update && sudo apt upgrade -y
```

### Paso 7. Instalar Docker (script oficial)
```bash
curl -fsSL https://get.docker.com -o get-docker.sh
sudo sh get-docker.sh
```

### Paso 8. Usar Docker sin escribir `sudo`
```bash
sudo usermod -aG docker $USER
```
Cierra la terminal de Ubuntu y vuelve a abrirla (o ejecuta `newgrp docker`).

### Paso 9. Arrancar Docker
```bash
sudo service docker start
```

### Paso 10. Probar que Docker funciona
```bash
docker --version
docker compose version
docker run hello-world
```
Si ves el mensaje **"Hello from Docker!"** ✅ todo está bien.

---

## PARTE 3 — Descargar y levantar Odoo 20 Community

Odoo necesita **dos contenedores**:
1. **PostgreSQL** (la base de datos — Odoo 20 pide PostgreSQL 16 o superior)
2. **Odoo 20** (la aplicación)

Usaremos **Docker Compose** para levantar los dos con un solo comando.

### Paso 11. Crear una carpeta para el proyecto
```bash
mkdir -p ~/odoo20 && cd ~/odoo20
mkdir addons config
```

### Paso 12. Descargar las imágenes
```bash
docker pull postgres:16
docker pull odoo:20.0
```

### Paso 13. Crear el archivo `docker-compose.yml`
```bash
nano docker-compose.yml
```
Pega esto dentro:

```yaml
services:
  db:
    image: postgres:16
    container_name: odoo20_db
    environment:
      - POSTGRES_DB=postgres
      - POSTGRES_USER=odoo
      - POSTGRES_PASSWORD=odoo
    volumes:
      - odoo-db-data:/var/lib/postgresql/data
    restart: unless-stopped

  odoo:
    image: odoo:20.0
    container_name: odoo20_web
    depends_on:
      - db
    ports:
      - "8069:8069"
    environment:
      - HOST=db
      - USER=odoo
      - PASSWORD=odoo
    volumes:
      - odoo-web-data:/var/lib/odoo
      - ./config:/etc/odoo
      - ./addons:/mnt/extra-addons
    restart: unless-stopped

volumes:
  odoo-db-data:
  odoo-web-data:
```

Guardar en nano: **Ctrl + O** → **Enter** → **Ctrl + X**

### Paso 14. Levantar Odoo
```bash
docker compose up -d
```

### Paso 15. Verificar que está corriendo
```bash
docker ps
```
Deben aparecer `odoo20_web` y `odoo20_db` con estado **Up**.

### Paso 16. Abrir Odoo en el navegador
En Windows, abre tu navegador y entra a:

👉 **http://localhost:8069**

Ahí crearás tu base de datos:
- **Master Password:** guárdala bien (sirve para administrar bases de datos)
- **Database Name:** ej. `prueba`
- **Email / Password:** tu usuario administrador de Odoo
- Marca **Demo data** si quieres datos de ejemplo

¡Listo! 🎉 Ya tienes Odoo 20 Community funcionando.

---

## 📌 Comandos útiles del día a día

> Siempre dentro de la carpeta `~/odoo20`

| Acción | Comando |
|---|---|
| Arrancar Docker (al abrir Ubuntu) | `sudo service docker start` |
| Encender Odoo | `docker compose up -d` |
| Apagar Odoo | `docker compose down` |
| Reiniciar Odoo | `docker compose restart odoo` |
| Ver logs de Odoo | `docker compose logs -f odoo` |
| Ver contenedores | `docker ps` |
| Entrar al contenedor de Odoo | `docker exec -it odoo20_web bash` |

> 💡 Tus módulos personalizados van en la carpeta `~/odoo20/addons`. Después de copiarlos, reinicia Odoo y en Odoo ve a **Aplicaciones → Actualizar lista de aplicaciones** (con el modo desarrollador activado).

> 💡 Para abrir la carpeta del proyecto desde el Explorador de Windows: dentro de `~/odoo20` ejecuta `explorer.exe .`

---

## 🛠️ Problemas comunes

**❌ `Cannot connect to the Docker daemon`**
Docker no está encendido:
```bash
sudo service docker start
```

**❌ `permission denied` al usar docker**
No cerraste la terminal después del Paso 8. Ciérrala y ábrela de nuevo.

**❌ `localhost:8069` no carga**
- Espera 20–30 segundos, Odoo tarda un poco en iniciar la primera vez.
- Revisa los logs: `docker compose logs -f odoo`

**❌ El puerto 8069 está ocupado**
Cambia en el `docker-compose.yml` la línea `"8069:8069"` por `"8070:8069"` y entra a `http://localhost:8070`.

**❌ `wsl --install` no funciona**
Actualiza Windows (Windows Update) y vuelve a intentarlo. También puedes instalar **Ubuntu** desde la Microsoft Store.

---

## 🧹 Borrar todo (si quieres empezar de cero)

⚠️ Esto **elimina las bases de datos** de Odoo:
```bash
cd ~/odoo20
docker compose down -v
```