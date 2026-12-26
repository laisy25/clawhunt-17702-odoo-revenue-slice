#!/bin/bash
set -u

mkdir -p /logs/verifier
rm -f /logs/verifier/reward.txt

export PGHOST=127.0.0.1
export PGUSER=odoo
export PGPASSWORD=odoo

isolated=0
ls /sys/class/net | tr '\n' ' ' > /logs/verifier/network_interfaces.txt
if [ "$(cat /logs/verifier/network_interfaces.txt)" = "lo " ]; then
  isolated=1
fi

# The PostgreSQL sidecar shares this container's network namespace.
for _ in $(seq 1 60); do
  if pg_isready -h 127.0.0.1 -p 5432 -U odoo >/dev/null 2>&1; then
    break
  fi
  sleep 1
done

# Stop any Odoo server the solver may have left running on port 8069.
pkill -x odoo 2>/dev/null || true
pkill -f "/usr/bin/odoo" 2>/dev/null || true
pkill -f "odoo-bin" 2>/dev/null || true

dropdb --if-exists -h 127.0.0.1 -U odoo verify_db >/dev/null 2>&1 || true
if ! createdb -h 127.0.0.1 -U odoo verify_db >/dev/null 2>&1; then
  echo "could not create verify_db" > /logs/verifier/odoo.log
  echo 0 > /logs/verifier/reward.txt
  exit 0
fi

odoo -d verify_db -i revenue_probe_tests --test-enable \
  --test-tags /revenue_probe_tests --stop-after-init --no-http \
  --without-demo=all --db_host=127.0.0.1 --db_user=odoo \
  --db_password=odoo \
  --addons-path=/mnt/extra-addons,/tests/addons,/usr/lib/python3/dist-packages/odoo/addons \
  > /logs/verifier/odoo.log 2>&1
status=$?

if [ "$status" -eq 0 ] \
  && [ "$isolated" -eq 1 ] \
  && grep -q "0 failed, 0 error(s) of 7 tests" /logs/verifier/odoo.log; then
  echo 1 > /logs/verifier/reward.txt
else
  echo 0 > /logs/verifier/reward.txt
fi

echo "NET_INTERFACES: $(cat /logs/verifier/network_interfaces.txt)"
cat /logs/verifier/odoo.log
exit 0
