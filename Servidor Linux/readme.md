# Homelab Linux Local — Windows 11 + WSL2 + Ubuntu

## 1. Descripción del proyecto

El objetivo de este proyecto es convertir una PC con Windows 11 en un pequeño servidor Linux local utilizando **WSL2 (Windows Subsystem for Linux 2) y Ubuntu**.

Este entorno permitirá alojar aplicaciones, bases de datos, servicios web, contenedores Docker y proyectos de desarrollo, sin necesidad de reemplazar Windows ni instalar Linux directamente en el hardware.

El proyecto estará orientado al aprendizaje de infraestructura, administración de servidores Linux, contenedores, redes y despliegue de aplicaciones.

---

## 2. Objetivos

- Convertir la PC en un servidor Linux local.
- Utilizar Ubuntu sobre WSL2.
- Administrar servicios Linux desde la terminal.
- Implementar contenedores Docker.
- Desplegar aplicaciones y bases de datos.
- Crear un entorno de desarrollo y pruebas.
- Acceder a los servicios desde el navegador.
- Permitir el acceso desde otros dispositivos de la red local.
- Aprender administración básica de servidores.
- Implementar respaldos y monitoreo.

---

## 3. Arquitectura del proyecto

La infraestructura estará organizada de la siguiente manera:

```text
PC Windows 11
│
├── Windows
│   ├── VS Code
│   ├── Docker Desktop
│   └── PowerShell
│
└── WSL2
    │
    └── Ubuntu Linux
        │
        ├── Docker
        │
        └── Servicios / Contenedores
            │
            ├── Odoo Community
            ├── PostgreSQL
            ├── Nginx
            ├── Portainer
            ├── Python / APIs
            └── Otros proyectos
```

### Flujo de infraestructura

```text
Usuario
  │
  ▼
Windows 11
  │
  ▼
WSL2
  │
  ▼
Ubuntu
  │
  ▼
Docker / Docker Compose
  │
  ├── Aplicaciones
  ├── Bases de datos
  ├── Servidores web
  └── Herramientas de administración
```

---

## 4. Tecnologías utilizadas

| Tecnología | Función |
|---|---|
| Windows 11 | Sistema operativo principal |
| WSL2 | Subsistema para ejecutar Linux |
| Ubuntu | Distribución Linux del servidor |
| Docker | Plataforma de contenedores |
| Docker Compose | Administración de múltiples contenedores |
| PostgreSQL | Sistema de gestión de bases de datos |
| Odoo Community | ERP de código abierto |
| Nginx | Servidor web y proxy inverso |
| Portainer | Administración visual de contenedores |
| Visual Studio Code | Editor de código |
| Git | Control de versiones |

---

## 5. Servicios que se pueden alojar

| Servicio | Descripción |
|---|---|
| Odoo Community | ERP para desarrollo y pruebas |
| PostgreSQL | Base de datos relacional |
| Portainer | Interfaz de administración Docker |
| Nginx | Servidor web y proxy inverso |
| Python | Desarrollo de aplicaciones y scripts |
| Node.js | Aplicaciones y servicios web |
| Redis | Caché y servicios auxiliares |
| APIs | Backend y servicios personalizados |
| Git | Repositorios locales de proyectos |

---

## 6. Requisitos iniciales

### Hardware

- PC con Windows 11.
- Procesador compatible con virtualización.
- Memoria RAM suficiente para Windows y los servicios.
- Espacio disponible en disco.
- Conexión de red local.

### Software

- Windows 11.
- WSL2.
- Ubuntu.
- Docker Desktop.
- Visual Studio Code (opcional).

---

## 7. Verificar WSL2

Abrir PowerShell y ejecutar:

```powershell
wsl --list --verbose
```

Resultado esperado:

```text
NAME      STATE      VERSION
Ubuntu    Running     2
```

Si Ubuntu utiliza WSL2, estará listo para trabajar como entorno Linux.

### Iniciar Ubuntu

```powershell
wsl -d Ubuntu
```

### Apagar WSL

```powershell
wsl --shutdown
```

> Este comando detiene todas las distribuciones WSL que estén ejecutándose.

---

## 8. Verificar Ubuntu

Dentro de Ubuntu, ejecutar:

### Ver información del kernel

```bash
uname -a
```

### Ver versión de Ubuntu

```bash
lsb_release -a
```

### Actualizar repositorios

```bash
sudo apt update
```

### Actualizar paquetes

```bash
sudo apt upgrade -y
```

---

## 9. Estructura de directorios del servidor

Se creará una estructura centralizada para administrar los servicios y proyectos.

```text
/home/brian/
│
└── server/
    │
    ├── docker/
    │   ├── odoo/
    │   ├── postgres/
    │   ├── nginx/
    │   └── portainer/
    │
    ├── projects/
    │   ├── python/
    │   ├── node/
    │   └── apis/
    │
    ├── backups/
    │
    ├── scripts/
    │
    ├── logs/
    │
    └── documentation/
```

### Crear directorios

```bash
mkdir -p ~/server/docker/{odoo,postgres,nginx,portainer}
mkdir -p ~/server/projects/{python,node,apis}
mkdir -p ~/server/{backups,scripts,logs,documentation}
```

### Ver estructura

```bash
tree ~/server
```

Si `tree` no está instalado:

```bash
sudo apt install tree -y
```

---

## 10. Docker en la infraestructura

Docker permitirá ejecutar aplicaciones de forma aislada mediante contenedores.

Los contenedores pueden tener:

- Aplicaciones.
- Bases de datos.
- Servidores web.
- Servicios de backend.
- Herramientas de administración.

### Docker Compose

Docker Compose permite definir varios servicios en un archivo YAML y administrarlos de forma conjunta.

Ejemplo conceptual:

```text
Docker Compose
│
├── Odoo
│
├── PostgreSQL
│
├── Nginx
│
└── Portainer
```

Los servicios pueden comunicarse mediante redes internas de Docker, sin necesidad de exponer todas las conexiones a la red local.

---

## 11. Acceso a los servicios

Los servicios pueden utilizar diferentes métodos de acceso.

### Desde Windows

```text
http://localhost:8069
```

### Desde Ubuntu

```text
http://localhost:8069
```

### Desde otros dispositivos de la red local

```text
http://IP_LOCAL_DE_LA_PC:8069
```

El acceso desde otros dispositivos dependerá del modo de red utilizado por WSL2 y de la configuración del firewall de Windows.

---

## 12. Configuración de red

WSL2 dispone de diferentes modalidades de networking.

### NAT (predeterminado)

- WSL utiliza una red virtual.
- Windows puede acceder a servicios de WSL mediante localhost en escenarios compatibles.
- Para acceder desde otros dispositivos de la LAN, puede ser necesaria configuración adicional.

### Mirrored Networking

En versiones compatibles de Windows 11 y WSL, el modo de red reflejado puede facilitar la comunicación entre Windows, WSL y la red local.

Permite mejorar la conectividad en determinados escenarios, pero puede requerir ajustes de firewall y configuración de red.

---

## 13. Seguridad

El servidor inicialmente estará destinado a una red local y a un entorno de desarrollo.

Medidas recomendadas:

- Mantener Ubuntu actualizado.
- Utilizar contraseñas seguras.
- No exponer servicios innecesarios.
- Evitar publicar bases de datos directamente en la red.
- Limitar los puertos accesibles.
- Revisar el firewall de Windows.
- Realizar copias de seguridad.
- Separar los entornos de pruebas y producción.
- No exponer servicios directamente a Internet sin una configuración de seguridad adecuada.

---

## 14. Limitaciones de WSL2 como servidor

WSL2 es adecuado para aprendizaje, desarrollo y servicios locales, pero tiene algunas limitaciones:

- La PC debe permanecer encendida.
- La suspensión de Windows puede interrumpir la disponibilidad de los servicios.
- WSL puede detenerse o reiniciarse.
- La conectividad de red puede cambiar.
- Los servicios pueden necesitar configuración para iniciar automáticamente.
- No reemplaza completamente a un servidor Linux dedicado para disponibilidad 24/7.

---

## 15. Plan de implementación

### Fase 1 — Preparación Linux

- [ ] Verificar WSL2.
- [ ] Verificar Ubuntu.
- [ ] Actualizar el sistema.
- [ ] Configurar usuario y permisos.
- [ ] Crear estructura de directorios.

### Fase 2 — Infraestructura Docker

- [ ] Verificar Docker Desktop.
- [ ] Verificar integración con Ubuntu WSL.
- [ ] Ejecutar contenedores de prueba.
- [ ] Aprender Docker Compose.
- [ ] Crear redes y volúmenes.

### Fase 3 — Despliegue de servicios

- [ ] Instalar PostgreSQL mediante Docker.
- [ ] Desplegar Odoo Community.
- [ ] Configurar persistencia.
- [ ] Crear servicios de prueba.
- [ ] Aprender a administrar logs.

### Fase 4 — Administración

- [ ] Configurar SSH para acceso local.
- [ ] Implementar monitoreo.
- [ ] Crear scripts de mantenimiento.
- [ ] Configurar backups.
- [ ] Revisar consumo de recursos.

### Fase 5 — Red local

- [ ] Identificar la IP local de la PC.
- [ ] Configurar networking de WSL.
- [ ] Revisar firewall.
- [ ] Acceder desde otros dispositivos de la red.
- [ ] Documentar los puertos de cada servicio.

---

## 16. Arquitectura final esperada

```text
┌───────────────────────────────────────────────────────┐
│                   PC WINDOWS 11                    │
│                                                   │
│  ┌───────────────────────────────────────────────┐  │
│  │                   WSL2                      │  │
│  │                                           │  │
│  │  ┌───────────────────────────────────────┐  │  │
│  │  │               UBUNTU                 │  │  │
│  │  │                                       │  │  │
│  │  │  ┌─────────────────────────────────┐  │  │  │
│  │  │  │             DOCKER              │  │  │  │
│  │  │  │                                 │  │  │  │
│  │  │  │  ┌─────────┐  ┌──────────────┐  │  │  │  │
│  │  │  │  │  ODOO   │  │  POSTGRESQL  │  │  │  │  │
│  │  │  │  └─────────┘  └──────────────┘  │  │  │  │
│  │  │  │                                 │  │  │  │
│  │  │  │  ┌─────────┐  ┌──────────────┐  │  │  │  │
│  │  │  │  │  NGINX  │  │  PORTAINER   │  │  │  │  │
│  │  │  │  └─────────┘  └──────────────┘  │  │  │  │  │
│  │  │  └─────────────────────────────────┘  │  │  │
│  │  └───────────────────────────────────────┘  │  │
│  └───────────────────────────────────────────────┘  │
└───────────────────────────────────────────────────────┘
```

---

## 17. Objetivo final

Construir un **Homelab Linux local** utilizando la PC personal como infraestructura de servicios, con Ubuntu en WSL2 y Docker como plataforma de ejecución.

Este laboratorio permitirá desarrollar habilidades en:

- Linux.
- Administración de servidores.
- Docker.
- Docker Compose.
- Redes.
- Bases de datos.
- Despliegue de aplicaciones.
- Seguridad.
- Automatización.
- DevOps.

La infraestructura podrá ampliarse progresivamente conforme se incorporen nuevos proyectos y servicios.

---

## 18. Referencias oficiales

- [WSL — Microsoft Learn](https://learn.microsoft.com/windows/wsl/)
- [WSL Networking — Microsoft Learn](https://learn.microsoft.com/es-es/windows/wsl/networking)
- [Docker Documentation](https://docs.docker.com/)
- [Docker Compose Documentation](https://docs.docker.com/compose/)
- [Ubuntu Documentation](https://documentation.ubuntu.com/)
- [PostgreSQL Documentation](https://www.postgresql.org/docs/)
- [Odoo Documentation](https://www.odoo.com/documentation/)