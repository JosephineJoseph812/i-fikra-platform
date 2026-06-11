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

# =========================================================
# ---------------------------------------------------------
# CREATE DOMAIN AS MICROSERVICE
# ---------------------------------------------------------
# =========================================================

set -e  # Exit on error


# Function to create module folders
create_module-folders() {
    
    MODULE_NAME=$(yq ".domains[$1].modules[$2].name" "$CONFIG_FILE")
    echo ""
    echo "========================================================="
    echo "MODULE: $MODULE_NAME"
    echo "========================================================="
    echo ""
    
    MODULE_PATH="services/$DOMAIN_NAME/src/modules/$MODULE_NAME"
    
    if [ ! -d "$MODULE_PATH" ]; then

        echo ""
        echo -e "\n${YELLOW}[${DOMAIN_NAME} - ${MODULE_NAME} - PRESENTATION LAYER]${NC}\n"s

        PRESENTATION_PATH="$MODULE_PATH/presentation"

        create_dir "$PRESENTATION_PATH"
        create_dir "$PRESENTATION_PATH/openapi"
        create_dir "$PRESENTATION_PATH/rest"
        create_dir "$PRESENTATION_PATH/grpc"
        create_dir "$PRESENTATION_PATH/routes"
        create_dir "$PRESENTATION_PATH/middlewares"
        create_dir "$PRESENTATION_PATH/shared"

        echo ""
        echo -e "\n${YELLOW}[${DOMAIN_NAME} - ${MODULE_NAME} - APPLICATION LAYER]${NC}\n"

        APPLICATION_PATH="$MODULE_PATH/application"

        create_dir "$APPLICATION_PATH"
        create_dir "$APPLICATION_PATH/use-cases"
        create_dir "$APPLICATION_PATH/dtos"
        create_dir "$APPLICATION_PATH/workflows"
        create_dir "$APPLICATION_PATH/ports"
        create_dir "$APPLICATION_PATH/services"
        create_dir "$APPLICATION_PATH/shared"

        echo ""
        echo -e "\n${YELLOW}[${DOMAIN_NAME} - ${MODULE_NAME} - DOMAIN LAYER]${NC}\n"

        DOMAIN_PATH="$MODULE_PATH/domain"

        create_dir "$DOMAIN_PATH"
        create_dir "$DOMAIN_PATH/aggregates"
        create_dir "$DOMAIN_PATH/specifications"
        create_dir "$DOMAIN_PATH/strategies"
        create_dir "$DOMAIN_PATH/repositories"
        create_dir "$DOMAIN_PATH/services"
        create_dir "$DOMAIN_PATH/shared"

        echo ""
        echo -e "\n${YELLOW}[${DOMAIN_NAME} - ${MODULE_NAME} - INFRASTRUCTURE LAYER]${NC}\n"

        INFRASTRUCTURE_PATH="$MODULE_PATH/infrastructure"

        create_dir "$INFRASTRUCTURE_PATH"
        create_dir "$INFRASTRUCTURE_PATH/persistence"
        create_dir "$INFRASTRUCTURE_PATH/cache"
        create_dir "$INFRASTRUCTURE_PATH/logging"
        create_dir "$INFRASTRUCTURE_PATH/monitoring"
        create_dir "$INFRASTRUCTURE_PATH/services"
        create_dir "$INFRASTRUCTURE_PATH/shared"
                
        echo -e "${GREEN}✓${NC} Created module folders: $MODULE_NAME"
    else
        echo -e "${YELLOW}⚠${NC} Module already exists: $MODULE_NAME"
    fi
}



CONFIG_FILE="$1"
DOMAIN_INDEX="$2"

DOMAIN_NAME=$(yq ".domains[$DOMAIN_INDEX].name" "$CONFIG_FILE")

echo ""
echo "================================================="
echo "CREATING DOMAIN AS MICROSERVICE: $DOMAIN_NAME"
echo "================================================="

echo -e "\n${BLUE}Creating source structure...${NC}\n"

create_dir "services/$DOMAIN_NAME"
create_dir "services/$DOMAIN_NAME/src"
create_dir "services/$DOMAIN_NAME/tests"

# =====================================================
# MODULES
# =====================================================

MODULE_COUNT=$(yq ".domains[$DOMAIN_INDEX].modules | length" "$CONFIG_FILE")

for ((m=0; m<MODULE_COUNT; m++))
do
    create_module-folders "$DOMAIN_INDEX" "$m"
done

#. scripts/generators/services/layers/create-domain-layer.sh 

#. scripts/generators/services/layers/create-shared-layer.sh

#. scripts/generators/services/layers/create-domain-layer.sh

#. scripts/generators/services/layers/create-presentation-layer.sh
#. scripts/generators/services/layers/create-application-layer.sh

#. scripts/generators/services/layers/create-infrastructure-layer.sh
