#!/bin/bash

set -e

# Usage: ./generate-manifests.sh <organization> <platform> <environment>
# Example: ./generate-manifests.sh i-fikra solutions dev

ORGANIZATION=${1:-i-fikra}
PLATFORM=${2:-solutions}
ENVIRONMENT=${3:-dev}

echo "🔨 Generating Kubernetes manifests for:"
echo "   Organization: $ORGANIZATION"
echo "   Platform: $PLATFORM"
echo "   Environment: $ENVIRONMENT"

# Paths
CLIENT_PATH="clients/$ORGANIZATION"
PLATFORM_PATH="$CLIENT_PATH/platforms/$PLATFORM"
ENV_FILE="$PLATFORM_PATH/infrastructure/$ENVIRONMENT/$ENVIRONMENT.yaml"
PLATFORM_FILE="$PLATFORM_PATH/platform.yaml"
INFRA_PATH="$PLATFORM_PATH/infrastructure/$ENVIRONMENT"
OUTPUT_PATH="build/$ORGANIZATION/$PLATFORM/$ENVIRONMENT"

# Check if files exist
if [ ! -f "$ENV_FILE" ]; then
    echo "❌ Environment file not found: $ENV_FILE"
    exit 1
fi

if [ ! -f "$PLATFORM_FILE" ]; then
    echo "❌ Platform file not found: $PLATFORM_FILE"
    exit 1
fi

# Create output directory
mkdir -p "$OUTPUT_PATH"

echo "📦 Loading configurations..."

# Parse YAML (using yq or python)
NAMESPACE="${ORGANIZATION}-${PLATFORM}-${ENVIRONMENT}"
DOMAIN=$(yq eval '.environment.domain.base' "$ENV_FILE" 2>/dev/null || echo "api.$PLATFORM.$ORGANIZATION.local")

echo "   Namespace: $NAMESPACE"
echo "   Domain: $DOMAIN"

# Generate namespace
echo "📝 Generating namespace..."
cat > "$OUTPUT_PATH/namespace.yaml" <<EOF
apiVersion: v1
kind: Namespace
metadata:
  name: $NAMESPACE
  labels:
    organization: $ORGANIZATION
    platform: $PLATFORM
    environment: $ENVIRONMENT
    managed-by: platform-builder
EOF

# Generate configmap from YAML
echo "📝 Generating configmap..."
cat > "$OUTPUT_PATH/configmap.yaml" <<EOF
apiVersion: v1
kind: ConfigMap
metadata:
  name: platform-config
  namespace: $NAMESPACE
data:
  ORGANIZATION_CODE: "$ORGANIZATION"
  PLATFORM_CODE: "$PLATFORM"
  ENVIRONMENT: "$ENVIRONMENT"
  DOMAIN: "$DOMAIN"
  LOG_LEVEL: "$(yq eval '.environment.services.builder.env.LOG_LEVEL // "INFO"' "$ENV_FILE")"
EOF

# Copy infrastructure files if they exist
if [ -d "$INFRA_PATH/kubernetes" ]; then
    echo "📋 Copying infrastructure manifests..."
    cp -r "$INFRA_PATH/kubernetes/"* "$OUTPUT_PATH/" 2>/dev/null || true
fi

# Generate ingress
echo "📝 Generating ingress..."
cat > "$OUTPUT_PATH/ingress.yaml" <<EOF
apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
  name: ${PLATFORM}-ingress
  namespace: $NAMESPACE
  annotations:
    nginx.ingress.kubernetes.io/ssl-redirect: "false"
    nginx.ingress.kubernetes.io/enable-cors: "true"

spec:
  ingressClassName: nginx
  rules:
  - host: $DOMAIN
    http:
      paths:
      - path: /
        pathType: Prefix
        backend:
          service:
            name: builder-service
            port:
              number: 80
EOF

# Generate Kong config
echo "📝 Generating Kong configuration..."
mkdir -p "$OUTPUT_PATH/kong"
cat > "$OUTPUT_PATH/kong/kong-config.yaml" <<EOF
apiVersion: v1
kind: ConfigMap
metadata:
  name: kong-declarative-config-${PLATFORM}
  namespace: kong
data:
  kong.yaml: |
    _format_version: "3.0"
    
    services:
    - name: ${ORGANIZATION}-${PLATFORM}-${ENVIRONMENT}
      url: http://builder-service.$NAMESPACE.svc.cluster.local:80
      routes:
      - name: ${PLATFORM}-api
        hosts:
        - $DOMAIN
        paths:
        - /
        strip_path: false
        preserve_host: true
      
      plugins:
      - name: correlation-id
      - name: request-transformer

      
      tags:
      - platform:$PLATFORM
      - org:$ORGANIZATION
      - env:$ENVIRONMENT
EOF

echo "✅ Manifests generated in: $OUTPUT_PATH"
echo ""
echo "📦 Generated files:"
ls -lh "$OUTPUT_PATH"