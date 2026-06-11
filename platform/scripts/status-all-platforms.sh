#!/bin/bash

echo "📊 Platform Status Report"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""

NAMESPACES=(
    "i-fikra-solutions-dev"
    "simw-dev"
    "lady-driver-dev"
)

for ns in "${NAMESPACES[@]}"; do
    echo "Platform: $ns"
    echo "──────────────────────────────────────────────────────────"
    
    if kubectl get namespace $ns &>/dev/null; then
        echo "✅ Namespace exists"
        
        # Pods
        echo ""
        echo "Pods:"
        kubectl get pods -n $ns --no-headers 2>/dev/null | awk '{print "  " $1 " - " $3}' || echo "  (none)"
        
        # Services
        echo ""
        echo "Services:"
        kubectl get svc -n $ns --no-headers 2>/dev/null | awk '{print "  " $1 " - " $2}' || echo "  (none)"
        
        # Ingress
        echo ""
        echo "Ingress:"
        kubectl get ingress -n $ns --no-headers 2>/dev/null | awk '{print "  " $3}' || echo "  (none)"
    else
        echo "❌ Namespace does not exist"
    fi
    
    echo ""
    echo ""
done

echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""
echo "Kong Status:"
echo "──────────────────────────────────────────────────────────"
kubectl get pods -n kong 2>/dev/null || echo "❌ Kong not deployed"
echo ""

echo "NGINX Ingress Status:"
echo "──────────────────────────────────────────────────────────"
kubectl get pods -n ingress-nginx 2>/dev/null || echo "❌ NGINX Ingress not deployed"