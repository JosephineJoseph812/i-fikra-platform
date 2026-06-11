#!/bin/bash

echo "🔍 Verifying Platform Setup"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""

# Check cluster
echo "1️⃣  Checking cluster..."
if kind get clusters | grep -q "i-fikra-platform-dev"; then
    echo "   ✅ Cluster exists"
else
    echo "   ❌ Cluster not found"
    exit 1
fi

# Check kubectl context
echo ""
echo "2️⃣  Checking kubectl context..."
current_context=$(kubectl config current-context)
if [[ "$current_context" == "kind-i-fikra-platform-dev" ]]; then
    echo "   ✅ Correct context: $current_context"
else
    echo "   ⚠️  Current context: $current_context"
    echo "   Run: kubectl config use-context kind-i-fikra-platform-dev"
fi

# Check NGINX Ingress
echo ""
echo "3️⃣  Checking NGINX Ingress..."
if kubectl get namespace ingress-nginx &>/dev/null; then
    nginx_ready=$(kubectl get pods -n ingress-nginx --no-headers 2>/dev/null | grep -c "Running")
    if [ $nginx_ready -gt 0 ]; then
        echo "   ✅ NGINX Ingress running ($nginx_ready pods)"
    else
        echo "   ⚠️  NGINX Ingress pods not running"
        kubectl get pods -n ingress-nginx
    fi
else
    echo "   ❌ NGINX Ingress not installed"
fi

# Check Kong
echo ""
echo "4️⃣  Checking Kong..."
if kubectl get namespace kong &>/dev/null; then
    kong_ready=$(kubectl get pods -n kong --no-headers 2>/dev/null | grep -c "Running")
    if [ $kong_ready -gt 0 ]; then
        echo "   ✅ Kong running ($kong_ready pods)"
    else
        echo "   ⚠️  Kong pods not running"
        kubectl get pods -n kong
    fi
else
    echo "   ❌ Kong not installed"
fi

# Check platform namespaces
echo ""
echo "5️⃣  Checking platform namespaces..."

NAMESPACES=(
    "i-fikra-solutions-dev"
    "simw-dev"
    "lady-driver-dev"
)

for ns in "${NAMESPACES[@]}"; do
    if kubectl get namespace $ns &>/dev/null; then
        pod_count=$(kubectl get pods -n $ns --no-headers 2>/dev/null | wc -l | tr -d ' ')
        running_count=$(kubectl get pods -n $ns --no-headers 2>/dev/null | grep -c "Running" || echo "0")
        echo "   ✅ $ns ($running_count/$pod_count running)"
    else
        echo "   ❌ $ns (not found)"
    fi
done

# Check /etc/hosts
echo ""
echo "6️⃣  Checking /etc/hosts..."
if grep -q "api.solutions.i-fikra.local" /etc/hosts; then
    echo "   ✅ DNS entries found in /etc/hosts"
    echo ""
    echo "   Entries:"
    grep -E "(solutions|simw|lady-driver)" /etc/hosts | sed 's/^/   /'
else
    echo "   ⚠️  DNS entries not found in /etc/hosts"
    echo ""
    echo "   Add with:"
    echo "   sudo sh -c 'cat >> /etc/hosts <<EOF"
    echo "127.0.0.1   api.solutions.i-fikra.local"
    echo "127.0.0.1   api.simw.local"
    echo "127.0.0.1   api.lady-driver.local"
    echo "EOF'"
fi

# Test connectivity
echo ""
echo "7️⃣  Testing connectivity..."

test_url() {
    local url=$1
    local name=$2
    
    if curl -s -o /dev/null -w "%{http_code}" --max-time 5 "$url" | grep -q "200\|404\|503"; then
        echo "   ✅ $name reachable"
    else
        echo "   ❌ $name not reachable"
    fi
}

test_url "http://api.solutions.i-fikra.local/health" "Solutions"
test_url "http://api.simw.local/health" "SIMW"
test_url "http://api.lady-driver.local/health" "Lady Driver"

echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "✅ Verification complete!"