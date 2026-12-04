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
