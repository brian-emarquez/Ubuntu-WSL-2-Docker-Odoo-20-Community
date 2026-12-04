```bash
[Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12
mkdir C:\odoo
cd C:\odoo
git clone --branch 20.0 --single-branch --depth 1 https://github.com/odoo/odoo.git odoo20
mkdir custom_addons, logs
```
-----------------------------------

```bash
cd C:\odoo\odoo20
python -m venv venv
Set-ExecutionPolicy RemoteSigned          # responde S
.\venv\Scripts\Activate.ps1
python -m pip install --upgrade pip setuptools wheel
pip install -r requirements.txt
pip install watchdog
r custom_addons, logs
```


------------------------------------


```bash
[options]
admin_passwd = UnaClaveMaestraMuyFuerte
db_host = localhost
db_port = 5432
db_user = odoo
db_password = UnaClaveSegura123
addons_path = C:\odoo\odoo20\addons,C:\odoo\custom_addons
http_port = 8069
http_interface = 0.0.0.0
logfile = C:\odoo\logs\odoo.log
```

---------------------------------------


```bash
cd C:\odoo\odoo20
.\venv\Scripts\Activate.ps1
python odoo-bin -c C:\odoo\odoo.conf --logfile= --dev=all
```

--------------------------------------


```bash
New-NetFirewallRule -DisplayName "Odoo 8069" -Direction Inbound -Protocol TCP -LocalPort 8069 -Action Allow
```


_Abrir Puestos_

```bash
New-NetFirewallRule -DisplayName "Odoo 8069" -Direction Inbound -Protocol TCP -LocalPort 8069 -Action Allow -Profile Any
```
---


## Correcion de usuario_

Arreglar el admin desde la consola de Odoo

1. Abre PowerShell y ejecuta estas tres líneas:

powershell

```bash
cd C:\odoo\odoo20
.\venv\Scripts\Activate.ps1
python odoo-bin shell -c C:\odoo\odoo.conf -d odoo_dev --logfile=
```

Espera a que aparezca >>>. Esa es la consola de Odoo. Odoo puede seguir corriendo en la otra ventana, no hace falta detenerlo.

2. Busca al admin. Escribe esto y presiona Enter:

python
```bash
admin = env.ref('base.user_admin')
```

Luego:

python
```bash
admin.login
```

Te mostrará el usuario con el que debes entrar, por ejemplo 'admin' o tu correo. Anótalo.

3. Devuélvele los permisos de administrador. Escribe esta línea completa y presiona Enter:

python
```bash
admin.write({'group_ids': [(3, env.ref('base.group_portal').id), (4, env.ref('base.group_user').id), (4, env.ref('base.group_system').id)]})
```
Si sale un error que menciona group_ids, escribe la misma línea pero con groups_id en lugar de group_ids.

4. Ponle una contraseña nueva:

python
```bash
admin.password = 'Admin2026'
```

5. Guarda los cambios. Si te saltas este paso, no se guarda nada:

python
```bash
env.cr.commit()
```

6. Sal de la consola:

python
```bash
exit()
```

7. Entra de nuevo. Abre una ventana de incógnito y ve a http://localhost:8069/web/login:

Usuario: el que anotaste en el paso 2
```bash
Contraseña: Admin2026
```
Ahora deberías entrar al panel normal de Odoo. Luego cambia esa contraseña desde Mi perfil.

Si algún paso muestra un error en rojo, mándame la captura de la consola.