#!/bin/bash

echo "🧪 Testing Platform Endpoints"
echo ""

sleep 5

PLATFORMS=(
    "api.solutions.i-fikra.local"
)

for domain in "${PLATFORMS[@]}"; do
    echo "Testing: http://$domain"
    
    echo "  Health:"
    curl -s "http://$domain/health" --max-time 5 | jq . 2>/dev/null || echo "  Not ready yet"
    
    echo ""
    echo "  Root:"
    curl -s "http://$domain/" --max-time 5 | jq . 2>/dev/null || echo "  Not ready yet"
    
    echo ""
done
