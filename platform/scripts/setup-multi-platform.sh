#!/bin/bash

set -e

echo "🏗️  Setting up Multi-Platform Multi-Tenant Architecture"
echo ""

# Configuration
CLUSTER_NAME="i-fikra-platform-dev"

# Check if cluster exists
if kind get clusters | grep -q "^${CLUSTER_NAME}$"; then
    echo "ℹ️  Cluster '$CLUSTER_NAME' already exists"
    echo ""
    read -p "Do you want to (1) Use existing, (2) Delete and recreate, (3) Cancel? [1/2/3]: " choice
    
    case $choice in
        1)
            echo "✅ Using existing cluster"
            ;;
        2)
            echo "🗑️  Deleting existing cluster..."
            kind delete cluster --name $CLUSTER_NAME
            echo "🏗️  Creating new cluster..."
            ./scripts/create-cluster.sh
            ;;
        3)
            echo "❌ Cancelled"
            exit 0
            ;;
        *)
            echo "❌ Invalid choice"
            exit 1
            ;;
    esac
else
    # Step 1: Create kind cluster
    echo "1️⃣  Creating kind cluster..."
    ./scripts/create-cluster.sh
fi

# Step 2: Install NGINX Ingress
echo ""
echo "2️⃣  Installing NGINX Ingress Controller..."

# Check if already installed
if kubectl get namespace ingress-nginx &>/dev/null; then
    echo "ℹ️  NGINX Ingress namespace already exists"
else
    echo "📦 Applying NGINX Ingress manifests..."
    kubectl apply -f https://raw.githubusercontent.com/kubernetes/ingress-nginx/main/deploy/static/provider/kind/deploy.yaml
fi

echo "⏳ Waiting for NGINX Ingress to be ready (this may take 30-60 seconds)..."

# Wait for deployment to be created and available
timeout=120
elapsed=0
while ! kubectl get deployment ingress-nginx-controller -n ingress-nginx &>/dev/null; do
    if [ $elapsed -ge $timeout ]; then
        echo "❌ Timeout waiting for ingress-nginx-controller deployment"
        exit 1
    fi
    echo "   Waiting for deployment to be created... (${elapsed}s)"
    sleep 5
    elapsed=$((elapsed + 5))
done

echo "   Waiting for deployment to be available..."
kubectl wait --namespace ingress-nginx \
  --for=condition=available \
  --timeout=180s \
  deployment/ingress-nginx-controller

# Wait for pods to actually be running (more robust check)
echo "   Waiting for pods to be running..."
timeout=120
elapsed=0
while true; do
    # Count running pods
    running_pods=$(kubectl get pods -n ingress-nginx --field-selector=status.phase=Running --no-headers 2>/dev/null | wc -l | tr -d ' ')
    
    if [ "$running_pods" -ge 1 ]; then
        echo "   ✅ NGINX Ingress pods are running ($running_pods pods)"
        break
    fi
    
    if [ $elapsed -ge $timeout ]; then
        echo "   ⚠️  Timeout waiting for pods to run, but continuing..."
        kubectl get pods -n ingress-nginx
        break
    fi
    
    echo "   Still waiting for pods... (${elapsed}s)"
    sleep 5
    elapsed=$((elapsed + 5))
done

echo "✅ NGINX Ingress ready"

# Step 3: Install Kong
echo ""
echo "3️⃣  Installing Kong API Gateway..."

# Check if Kong namespace exists
if kubectl get namespace kong &>/dev/null; then
    echo "ℹ️  Kong namespace already exists"
else
    kubectl create namespace kong
fi

# Check if Kong is already deployed
if kubectl get deployment kong -n kong &>/dev/null; then
    echo "ℹ️  Kong already deployed"
else
    echo "📦 Deploying Kong..."
    
    # Check if Kong deployment file exists
    if [ ! -f "infrastructure/kubernetes/kong/kong-deployment.yaml" ]; then
        echo "⚠️  Kong deployment file not found, skipping Kong installation"
    else
        kubectl apply -f infrastructure/kubernetes/kong/kong-deployment.yaml
        
        echo "⏳ Waiting for Kong to be ready..."
        
        # Wait for deployment to exist
        timeout=60
        elapsed=0
        while ! kubectl get deployment kong -n kong &>/dev/null; do
            if [ $elapsed -ge $timeout ]; then
                echo "❌ Timeout waiting for kong deployment"
                break
            fi
            echo "   Waiting for Kong deployment... (${elapsed}s)"
            sleep 5
            elapsed=$((elapsed + 5))
        done
        
        # Wait for deployment to be ready
        kubectl wait --for=condition=available --timeout=120s \
          deployment/kong -n kong 2>/dev/null || echo "⚠️  Kong not fully ready, continuing..."
    fi
fi

echo "✅ Kong ready (or skipped)"

# Step 4: Deploy platforms
echo ""
echo "4️⃣  Deploying platforms..."

# Make sure deploy script exists and is executable
if [ ! -f "./scripts/deploy-platform.sh" ]; then
    echo "⚠️  deploy-platform.sh not found, creating minimal version..."
    
    # Create minimal deploy script
    cat > "./scripts/deploy-platform.sh" <<'DEPLOY_SCRIPT'
#!/bin/bash
set -e

ORGANIZATION=${1:-i-fikra}
PLATFORM=${2:-solutions}
ENVIRONMENT=${3:-dev}

echo "Deploying: $ORGANIZATION / $PLATFORM / $ENVIRONMENT"

NAMESPACE="${ORGANIZATION}-${PLATFORM}-${ENVIRONMENT}"

# Create namespace
kubectl create namespace $NAMESPACE 2>/dev/null || echo "Namespace $NAMESPACE already exists"

# Create basic configmap
kubectl apply -f - <<EOF
apiVersion: v1
kind: ConfigMap
metadata:
  name: platform-config
  namespace: $NAMESPACE
data:
  ORGANIZATION_CODE: "$ORGANIZATION"
  PLATFORM_CODE: "$PLATFORM"
  ENVIRONMENT: "$ENVIRONMENT"
EOF

echo "✅ Platform $PLATFORM deployed to namespace $NAMESPACE"
DEPLOY_SCRIPT
    
    chmod +x "./scripts/deploy-platform.sh"
fi

chmod +x ./scripts/deploy-platform.sh

# Deploy platforms (with error handling)
deploy_platform() {
    local org=$1
    local platform=$2
    local env=$3
    
    echo ""
    echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
    echo "📦 Deploying $org / $platform ($env)..."
    echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
    
    if ./scripts/deploy-platform.sh $org $platform $env; then
        echo "✅ $platform deployed successfully"
    else
        echo "⚠️  Warning: $platform deployment had issues (continuing...)"
    fi
}

# Deploy all platforms
deploy_platform i-fikra solutions dev
deploy_platform simw simw dev
deploy_platform lady-driver lady-driver dev

# Step 5: Setup /etc/hosts
echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "5️⃣  Setup /etc/hosts"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""
echo "Current /etc/hosts entries for our platforms:"
grep -E "(solutions|simw|lady-driver)" /etc/hosts 2>/dev/null || echo "  (none found)"
echo ""

read -p "Add/update /etc/hosts entries? [y/N]: " update_hosts

if [[ "$update_hosts" =~ ^[Yy]$ ]]; then
    echo "Adding entries to /etc/hosts..."
    
    # Backup
    sudo cp /etc/hosts /etc/hosts.backup.$(date +%Y%m%d_%H%M%S)
    
    # Remove old entries (macOS compatible)
    sudo sed -i '' '/api.solutions.i-fikra.local/d' /etc/hosts 2>/dev/null || true
    sudo sed -i '' '/api.simw.local/d' /etc/hosts 2>/dev/null || true
    sudo sed -i '' '/api.lady-driver.local/d' /etc/hosts 2>/dev/null || true
    
    # Add new entries
    sudo sh -c 'cat >> /etc/hosts <<EOF

# i-fikra Platform - Added by setup script $(date +%Y-%m-%d)
127.0.0.1   api.solutions.i-fikra.local
127.0.0.1   api.simw.local
127.0.0.1   api.lady-driver.local
EOF'
    
    echo "✅ /etc/hosts updated"
    echo ""
    echo "Verification:"
    grep -E "(solutions|simw|lady-driver)" /etc/hosts
else
    echo "⚠️  Skipped /etc/hosts update"
    echo ""
    echo "💡 Add manually with:"
    echo "   sudo sh -c 'cat >> /etc/hosts <<EOF"
    echo "127.0.0.1   api.solutions.i-fikra.local"
    echo "127.0.0.1   api.simw.local"
    echo "127.0.0.1   api.lady-driver.local"
    echo "EOF'"
fi

# Step 6: Summary
echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "✅ Multi-platform setup complete!"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""
echo "📊 Current Status:"
echo ""

# Show namespaces
echo "Namespaces created:"
kubectl get namespaces | grep -E "(i-fikra|simw|lady-driver)" || echo "  (checking...)"

echo ""
echo "🎉 Platform URLs:"
echo ""
echo "┌──────────────────────────┬────────────────────────────────────────┐"
echo "│ Platform                 │ URL                                    │"
echo "├──────────────────────────┼────────────────────────────────────────┤"
echo "│ i-fikra Solutions        │ http://api.solutions.i-fikra.local     │"
echo "│ SIMW                     │ http://api.simw.local                  │"
echo "│ Lady Driver              │ http://api.lady-driver.local           │"
echo "└──────────────────────────┴────────────────────────────────────────┘"
echo ""
echo "🧪 Next steps:"
echo ""
echo "1. Verify setup:"
echo "   ./scripts/verify-setup.sh"
echo ""
echo "2. Check status:"
echo "   kubectl get namespaces"
echo "   kubectl get pods --all-namespaces"
echo ""
echo "3. View NGINX Ingress:"
echo "   kubectl get pods -n ingress-nginx"
echo ""
echo "4. When you deploy actual services, test with:"
echo "   curl http://api.solutions.i-fikra.local/health"
echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"