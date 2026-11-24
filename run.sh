#!/bin/bash
# BusinessSimplifier Lead Engine — one-command starter pack
# Usage:  ./run.sh "Cape Town"
# Generates a CSV of leads for several high-value categories at once.

set -e
cd "$(dirname "$0")/leadgen"

AREA="${1:-Cape Town}"

echo ""
echo "=============================================="
echo " BusinessSimplifier Lead Engine"
echo " Starter pack for: $AREA"
echo "=============================================="
echo ""

for CAT in restaurants salons dentists home_services estate_agents gyms; do
  echo ""
  echo ">>> $CAT"
  python3 leadgen.py --area "$AREA" --category "$CAT" --limit 50 --enrich || \
    echo "    (skipped $CAT — servers busy, try again later)"
done

echo ""
echo "=============================================="
echo " Done. Open the 'output' folder to see your CSV files."
echo " Tip: sort each file by 'lead_score' — best leads on top."
echo "=============================================="
