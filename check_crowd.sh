#!/bin/bash
echo "🔴 LIVE CROWD DATA CHECK"
echo "========================"
echo ""
curl -s http://localhost:8000/alerts/crowd | python3 -c "
import sys, json
from datetime import datetime

data = json.load(sys.stdin)
if not data:
    print('No crowd data available yet.')
    print('Data updates every 15 minutes.')
else:
    print(f'Found {len(data)} active alerts:\n')
    for z in data[:5]:
        density = z['density_score']
        status = '🚨 Very Crowded' if density > 0.7 else '⚠️ Moderately Crowded' if density > 0.5 else '✅ Normal'
        print(f'📍 {z[\"zone_name\"]}')
        print(f'   Density: {density:.0%}')
        print(f'   Status: {status}')
        print(f'   Updated: {z[\"timestamp\"][:19]}')
        print(f'   GPS: {z[\"gps_lat\"]}, {z[\"gps_lng\"]}')
        print(f'   Google Maps: https://maps.google.com/?q={z[\"gps_lat\"]},{z[\"gps_lng\"]}')
        print('')
"
echo ""
echo "💡 To verify:"
echo "1. Open Google Maps links above"
echo "2. Check live Mecca stream"
echo "3. Compare with density percentages"
