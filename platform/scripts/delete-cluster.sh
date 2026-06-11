#!/bin/bash

set -e

CLUSTER_NAME="i-fikra-platform-dev"

echo "🗑️  Deleting kind cluster: $CLUSTER_NAME"

if kind get clusters | grep -q "^${CLUSTER_NAME}$"; then
    kind delete cluster --name $CLUSTER_NAME
    echo "✅ Cluster deleted: $CLUSTER_NAME"
else
    echo "ℹ️  Cluster does not exist: $CLUSTER_NAME"
fi