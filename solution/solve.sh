#!/bin/bash
# Apply the reference solution inside the Odoo container.
set -euo pipefail

SOLUTION_DIR="${SOLUTION_DIR:-/solution}"
APP_DIR="${APP_DIR:-/mnt/extra-addons}"

cp "$SOLUTION_DIR/addons/revenue_probe/models/revenue_probe.py" \
   "$APP_DIR/revenue_probe/models/revenue_probe.py"

echo "reference allocation applied to $APP_DIR/revenue_probe"
