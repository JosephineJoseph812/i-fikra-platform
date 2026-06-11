#!/bin/bash

set -e

# Usage: ./deploy-platform.sh <organization> <platform> <environment>
# Example: ./deploy-platform.sh i-fikra solutions dev

ORGANIZATION=${1:-i-fikra}
PLATFORM=${2:-solutions}
ENVIRONMENT=${3:-dev}

echo "🚀 Deploying Platform:"
echo "   Organization: $ORGANIZATION"
echo "   Platform: $PLATFORM"
echo "   Environment: $ENVIRONMENT"
echo ""

# Step 1: Generate manifests
echo "1️⃣  Generating manifests..."
./scripts/generate-manifests.sh $ORGANIZATION $PLATFORM $ENVIRONMENT

MANIFEST_PATH="build/$ORGANIZATION/$PLATFORM/$ENVIRONMENT"

# Step 2: Build Docker image
echo ""
echo "2️⃣  Building Docker image..."
docker build -t builder:${PLATFORM}-${ENVIRONMENT} -f infrastructure/docker/builder.Dockerfile .

# Step 3: Load into cluster
CLUSTER_NAME="${ORGANIZATION}-${PLATFORM}-${ENVIRONMENT}"
echo ""
echo "3️⃣  Loading image into cluster: $CLUSTER_NAME"
kind load docker-image builder:${PLATFORM}-${ENVIRONMENT} --name $CLUSTER_NAME 2>/dev/null || \
kind load docker-image builder:${PLATFORM}-${ENVIRONMENT} --name i-fikra-platform-dev

# Step 4: Apply manifests
echo ""
echo "4️⃣  Applying Kubernetes manifests..."
kubectl apply -f "$MANIFEST_PATH/namespace.yaml"
kubectl apply -f "$MANIFEST_PATH/configmap.yaml"

# Apply all other manifests
for file in "$MANIFEST_PATH"/*.yaml; do
    if [[ "$file" != *"namespace.yaml" && "$file" != *"configmap.yaml" ]]; then
        kubectl apply -f "$file"
    fi
done

# Apply Kong config if exists
if [ -d "$MANIFEST_PATH/kong" ]; then
    kubectl apply -f "$MANIFEST_PATH/kong/"
fi

NAMESPACE="${ORGANIZATION}-${PLATFORM}-${ENVIRONMENT}"

# Step 5: Wait for deployment
echo ""
echo "5️⃣  Waiting for deployment..."
kubectl wait --for=condition=available --timeout=120s \
  deployment/builder -n $NAMESPACE 2>/dev/null || echo "⚠️  Waiting skipped (deployment may not exist yet)"

# Step 6: Show status
echo ""
echo "✅ Deployment complete!"
echo ""
echo "📊 Status:"
kubectl get pods -n $NAMESPACE
echo ""
kubectl get svc -n $NAMESPACE
echo ""
kubectl get ingress -n $NAMESPACE

# Step 7: Get domain
DOMAIN=$(kubectl get ingress -n $NAMESPACE -o jsonpath='{.items[0].spec.rules[0].host}' 2>/dev/null || echo "unknown")

echo ""
echo "🌐 Access URLs:"
echo "   API: http://$DOMAIN"
echo "   Docs: http://$DOMAIN/docs"
echo "   Health: http://$DOMAIN/health"
echo ""
echo "💡 Add to /etc/hosts:"
echo "   127.0.0.1   $DOMAIN"