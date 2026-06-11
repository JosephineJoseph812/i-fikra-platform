#!/bin/bash

set -e

CLUSTER_NAME="i-fikra-platform-dev"

echo "🏗️  Creating kind cluster: $CLUSTER_NAME"

kind create cluster --name $CLUSTER_NAME --config - <<EOF
kind: Cluster
apiVersion: kind.x-k8s.io/v1alpha4
nodes:
- role: control-plane
  kubeadmConfigPatches:
  - |
    kind: InitConfiguration
    nodeRegistration:
      kubeletExtraArgs:
        node-labels: "ingress-ready=true"
  extraPortMappings:
  - containerPort: 80
    hostPort: 80
    protocol: TCP
  - containerPort: 443
    hostPort: 443
    protocol: TCP
  - containerPort: 30080
    hostPort: 30080
    protocol: TCP
  - containerPort: 30081
    hostPort: 30081
    protocol: TCP
EOF

echo "✅ Cluster created: $CLUSTER_NAME"
echo ""
echo "Cluster info:"
kubectl cluster-info --context kind-$CLUSTER_NAME