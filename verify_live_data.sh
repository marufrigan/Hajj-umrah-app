#!/bin/bash
echo "🔍 VERIFYING LIVE CROWD DATA"
echo "============================"
echo ""

# Check 1: Current data
echo "1️⃣ Current Data:"
curl -s http://localhost:8000/alerts/crowd | python3 -c "
import sys, json
from datetime import datetime
data = json.load(sys.stdin)
if data:
    print(f'   ✅ Found {len(data)} alerts')
    latest = data[0]
    print(f'   Zone: {latest[\"zone_name\"]}')
    print(f'   Density: {latest[\"density_score\"]:.0%}')
    print(f'   Updated: {latest[\"timestamp\"][:19]}')
    print(f'   Status: {\"Very Crowded\" if latest[\"density_score\"] > 0.7 else \"Moderately Crowded\" if latest[\"density_score\"] > 0.5 else \"Normal\"}')
else:
    print('   ❌ No data found')
"
echo ""

# Check 2: Test chatbot
echo "2️⃣ Testing Chatbot:"
response=$(curl -s -X POST "http://localhost:8000/chatbot/message" \
  -H "Content-Type: application/json" \
  -d '{"message": "is tawaf area crowded?", "language": "en"}')
echo "$response" | python3 -c "
import sys, json
r = json.load(sys.stdin)
if 'density' in r['response'].lower() or '%' in r['response']:
    print('   ✅ Chatbot retrieving live data')
    print(f'   Intent: {r[\"intent\"]}')
    print(f'   Language: {r[\"detected_language\"]}')
else:
    print('   ⚠️  Chatbot not showing density data')
"
echo ""

# Check 3: Multiple zones
echo "3️⃣ Checking Zones:"
curl -s http://localhost:8000/alerts/crowd | python3 -c "
import sys, json
data = json.load(sys.stdin)
zones = set(z['zone_name'] for z in data)
print(f'   Zones with data: {len(zones)}')
for zone in zones:
    print(f'   - {zone}')
if len(zones) > 1:
    print('   ✅ Multiple zones monitored')
else:
    print('   ⚠️  Only one zone found')
"
echo ""

# Check 4: Instructions
echo "4️⃣ To Verify Updates:"
echo "   Run this script again in 15-20 minutes"
echo "   Compare timestamps - they should change!"
echo ""
echo "   Or run: ./monitor_crowd.sh (if created)"
echo ""
