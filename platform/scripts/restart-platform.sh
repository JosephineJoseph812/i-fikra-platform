#!/bin/bash

set -e

# Usage: ./restart-platform.sh <organization> <platform> <environment>
# Example: ./restart-platform.sh i-fikra solutions dev

ORGANIZATION=${1:-i-fikra}
PLATFORM=${2:-solutions}
ENVIRONMENT=${3:-dev}

NAMESPACE="${ORGANIZATION}-${PLATFORM}-${ENVIRONMENT}"

echo "🔄 Restarting platform: $NAMESPACE"
echo ""

if ! kubectl get namespace $NAMESPACE &>/dev/null; then
    echo "❌ Namespace does not exist: $NAMESPACE"
    exit 1
fi

echo "📦 Restarting deployments..."
kubectl rollout restart deployment -n $NAMESPACE

echo "⏳ Waiting for rollout..."
kubectl rollout status deployment -n $NAMESPACE

echo ""
echo "✅ Platform restarted successfully"
echo ""
echo "📊 Current status:"
kubectl get pods -n $NAMESPACE