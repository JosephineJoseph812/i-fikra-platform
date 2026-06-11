#!/bin/bash

set -e

echo "🧹 Cleanup All Platforms"
echo ""

read -p "This will delete ALL platform namespaces. Continue? [y/N]: " confirm

if [[ ! "$confirm" =~ ^[Yy]$ ]]; then
    echo "❌ Cancelled"
    exit 0
fi

echo ""
echo "🗑️  Deleting platform namespaces..."

NAMESPACES=(
    "i-fikra-solutions-dev"
    "simw-dev"
    "lady-driver-dev"
)

for ns in "${NAMESPACES[@]}"; do
    if kubectl get namespace $ns &>/dev/null; then
        echo "Deleting namespace: $ns"
        kubectl delete namespace $ns --wait=true
    else
        echo "Skipping (not found): $ns"
    fi
done

echo ""
echo "🗑️  Deleting Kong namespace..."
kubectl delete namespace kong --wait=true 2>/dev/null || echo "Kong namespace not found"

echo ""
read -p "Delete entire cluster? [y/N]: " delete_cluster

if [[ "$delete_cluster" =~ ^[Yy]$ ]]; then
    echo "🗑️  Deleting cluster..."
    kind delete cluster --name i-fikra-platform-dev
    echo "✅ Cluster deleted"
else
    echo "ℹ️  Cluster kept"
fi

echo ""
echo "✅ Cleanup complete!"