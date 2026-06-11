#!/bin/bash

echo "🔧 Fixing and rebuilding Docker images..."
echo ""

# 1. Build the builder image
echo "1️⃣  Building builder image..."
docker build -t builder:dev -f infrastructure/docker/builder.Dockerfile .

# Check if build succeeded
if [ $? -eq 0 ]; then
    echo "✅ Docker image built successfully"
else
    echo "❌ Docker build failed"
    exit 1
fi

# 2. Load into kind
echo ""
echo "2️⃣  Loading image into kind cluster..."
kind load docker-image builder:dev --name i-fikra-platform-dev

# 3. Apply manifests for all platforms
echo ""
echo "3️⃣  Deploying to Kubernetes..."

for manifest_dir in build/i-fikra/solutions/dev build/i-fikra/marketplace/dev build/apa/simw/dev build/lady-driver/main/dev; do
    if [ -d "$manifest_dir" ]; then
        echo "   Deploying: $manifest_dir"
        kubectl apply -f "$manifest_dir/namespace.yaml" 2>/dev/null || true
        kubectl apply -f "$manifest_dir/configmap.yaml" 2>/dev/null || true
        kubectl apply -f "$manifest_dir/deployment.yaml" 2>/dev/null || true
        kubectl apply -f "$manifest_dir/ingress.yaml" 2>/dev/null || true
    fi
done

echo ""
echo "✅ Deployment complete!"
echo ""
echo "Check status:"
echo "  kubectl get pods --all-namespaces"