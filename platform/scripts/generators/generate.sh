#!/bin/bash
# =========================================================
# =========================================================
# ---------------------------------------------------------
# i-Fikra Enterprise Platform
# Copyright (c) i-Fikra
# All Rights Reserved.
# ---------------------------------------------------------
# =========================================================
# =========================================================

set -e  # Exit on error

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color


echo -e "${BLUE}========================================${NC}"
echo -e "${BLUE}Structure Generator${NC}"
echo -e "${BLUE}========================================${NC}\n"

# =========================================================
# HELPERS
# =========================================================

# Function to create directory
create_dir() {
    if [ ! -d "$1" ]; then
        mkdir -p "$1"
        echo -e "${GREEN}✓${NC} Created directory: $1"
    else
        echo -e "${YELLOW}⚠${NC} Directory already exists: $1"
    fi
}

# Function to create empty file
create_file() {
    if [ ! -f "$1" ]; then
        touch "$1"
        echo -e "${GREEN}✓${NC} Created file: $1"
    else
        echo -e "${YELLOW}⚠${NC} File already exists: $1"
    fi
}

# Function to create file with content
create_file_with_content() {
    if [ ! -f "$1" ]; then
        echo "$2" > "$1"
        echo -e "${GREEN}✓${NC} Created file with content: $1"
    else
        echo -e "${YELLOW}⚠${NC} File already exists: $1"
    fi
}


echo -e "\n${BLUE}Creating source structure...${NC}\n"

# =========================================================
# DOMAINS
# =========================================================

DOMAINS_CONFIG_FILE="scripts/config/domains.yaml"
DOMAIN_COUNT=$(yq '.domains | length' "$DOMAINS_CONFIG_FILE")

for ((d=0; d<DOMAIN_COUNT; d++))
do
    . scripts/generators/services/generate-service.sh \
        "$DOMAINS_CONFIG_FILE" \
        "$d"
done