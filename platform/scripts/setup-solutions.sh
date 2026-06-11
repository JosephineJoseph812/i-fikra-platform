#!/bin/bash

set -e

# Configuration
CLUSTER_NAME="i-fikra-platform-dev"
./scripts/deploy-platform.sh i-fikra solutions dev
# Step 1: Create kind cluster
echo "Creating kind cluster..."
./scripts/create-cluster.sh


# Step 2: Install NGINX Ingress
echo ""
echo "Installing NGINX Ingress Controller..."
kubectl apply -f https://raw.githubusercontent.com/kubernetes/ingress-nginx/main/deploy/static/provider/kind/deploy.yaml


echo "Waiting for NGINX Ingress to be ready (this may take 30-60 seconds)..."
# Wait for deployment to be created and available
timeout=360
elapsed=0
while ! kubectl get deployment ingress-nginx-controller -n ingress-nginx &>/dev/null; do
    if [ $elapsed -ge $timeout ]; then
        echo "Timeout waiting for ingress-nginx-controller deployment"
        exit 1
    fi
    echo "   Waiting for deployment to be created... (${elapsed}s)"
    sleep 10
    elapsed=$((elapsed + 10))
done

echo "   Waiting for deployment to be available..."
kubectl wait --namespace ingress-nginx \
  --for=condition=available \
  --timeout=360s \
  deployment/ingress-nginx-controller

# Wait for pods to actually be running (more robust check)
echo "   Waiting for pods to be running..."
timeout=360
elapsed=0
while true; do
    # Count running pods
    running_pods=$(kubectl get pods -n ingress-nginx --field-selector=status.phase=Running --no-headers 2>/dev/null | wc -l | tr -d ' ')
    
    if [ "$running_pods" -ge 1 ]; then
        echo "   NGINX Ingress pods are running ($running_pods pods)"
        break
    fi
    
    if [ $elapsed -ge $timeout ]; then
        echo "   Timeout waiting for pods to run, but continuing..."
        kubectl get pods -n ingress-nginx
        break
    fi
    
    echo "   Still waiting for pods... (${elapsed}s)"
    sleep 10
    elapsed=$((elapsed + 10))
done

echo "NGINX Ingress ready"

# Step 3: Install Kong
echo ""
echo "Installing Kong API Gateway..."

# Check if Kong namespace exists
if kubectl get namespace kong &>/dev/null; then
    echo "Kong namespace already exists"
else
    kubectl create namespace kong
fi

# Check if Kong is already deployed
if kubectl get deployment kong -n kong &>/dev/null; then
    echo "Kong already deployed"
else
    echo "Deploying Kong..."
    
    # Check if Kong deployment file exists
    if [ ! -f "infrastructure/kubernetes/kong/kong-deployment.yaml" ]; then
        echo "Kong deployment file not found, skipping Kong installation"
    else
        kubectl apply -f infrastructure/kubernetes/kong/kong-deployment.yaml
        
        echo "Waiting for Kong to be ready..."
        
        # Wait for deployment to exist
        timeout=360
        elapsed=0
        while ! kubectl get deployment kong -n kong &>/dev/null; do
            if [ $elapsed -ge $timeout ]; then
                echo "Timeout waiting for kong deployment"
                break
            fi
            echo "   Waiting for Kong deployment... (${elapsed}s)"
            sleep 10
            elapsed=$((elapsed + 10))
        done
        
        # Wait for deployment to be ready
        kubectl wait --for=condition=available --timeout=360s \
          deployment/kong -n kong 2>/dev/null || echo " Kong not fully ready, continuing..."
    fi
fi

echo "Kong ready (or skipped)"

# Step 4: Deploy platforms
echo ""
echo "Deploying platforms..."

# Deploy platforms (with error handling)
deploy_platform() {
    local org=$1
    local platform=$2
    local env=$3
    
    echo ""
    echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
    echo "Deploying $org / $platform ($env)..."
    echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
    
    if ./scripts/deploy-platform.sh $org $platform $env; then
        echo " $platform deployed successfully"
    else
        echo "  Warning: $platform deployment had issues (continuing...)"
    fi
}


deploy_platform i-fikra solutions dev

docker build -t builder:dev -f infrastructure/docker/builder.Dockerfile .

# Check if build succeeded
if [ $? -eq 0 ]; then
    echo "Docker image built successfully"
else
    echo "Docker build failed"
    exit 1
fi

# 2. Load into kind
echo ""
echo "Loading image into kind cluster..."
kind load docker-image builder:dev --name i-fikra-platform-dev

        echo "   Deploying: build/i-fikra/solutions/dev"
        kubectl apply -f "build/i-fikra/solutions/dev/namespace.yaml" 2>/dev/null || true
        kubectl apply -f "build/i-fikra/solutions/dev/configmap.yaml" 2>/dev/null || true
        kubectl apply -f "build/i-fikra/solutions/dev/deployment.yaml" 2>/dev/null || true
        kubectl apply -f "build/i-fikra/solutions/dev/ingress.yaml" 2>/dev/null || true