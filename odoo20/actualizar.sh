#!/usr/bin/env bash
# Reinicia Odoo y actualiza los módulos de ./addons en un solo paso.
#
# Uso:
#   ./actualizar.sh                    -> actualiza todos los módulos de ./addons en la base odoo20
#   ./actualizar.sh productos_no_aptos -> actualiza solo ese módulo (varios separados por coma)
#   DB=otra_base ./actualizar.sh       -> usa otra base de datos
set -euo pipefail

cd "$(dirname "$(readlink -f "$0")")"

DB="${DB:-odoo20}"

if [ $# -gt 0 ]; then
    MODULOS="$1"
else
    # Todos los módulos de ./addons (carpetas con __manifest__.py)
    MODULOS="$(find addons -mindepth 2 -maxdepth 2 -name __manifest__.py -printf '%h\n' \
        | xargs -n1 basename | sort | paste -sd, -)"
fi

if [ -z "$MODULOS" ]; then
    echo "No se encontraron módulos en ./addons" >&2
    exit 1
fi

echo "==> Base de datos: $DB"
echo "==> Módulos:       $MODULOS"

echo "==> Levantando PostgreSQL..."
docker compose up -d db

echo "==> Deteniendo Odoo..."
docker compose stop odoo

echo "==> Actualizando módulos..."
docker compose run --rm --no-deps odoo odoo -d "$DB" -u "$MODULOS" --stop-after-init --no-http

echo "==> Iniciando Odoo..."
docker compose up -d odoo

echo "==> Listo: http://localhost:8069"
