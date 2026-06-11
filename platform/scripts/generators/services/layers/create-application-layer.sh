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
# CREATE APPLICATION LAYER - CLEAN ARCHITECTURE
# ---------------------------------------------------------
# =========================================================

set -e  # Exit on error


# Function to create module
create_application_module() {
    
    MODULE_NAME=$(yq ".domains[$1].modules[$2].name" "$CONFIG_FILE")
    echo ""
    echo "MODULE: $MODULE_NAME"


    MODULE_PATH="$APPLICATION_PATH/modules/$MODULE_NAME"

    if [ ! -d "$MODULE_PATH" ]; then
        create_dir "$MODULE_PATH"
        create_dir "$MODULE_PATH/aggregates"
        create_dir "$MODULE_PATH/specifications"
        create_dir "$MODULE_PATH/strategies"

        # =====================================================
        # AGGREGATES
        # =====================================================

        AGGREGATE_COUNT=$(yq ".domains[$1].modules[$2].aggregates | length" "$CONFIG_FILE")

        for ((a=0; a<AGGREGATE_COUNT; a++))
        do
            create_aggregate "$1" "$2" "$a"
        done
                
        echo -e "${GREEN}✓${NC} Created module: $MODULE_NAME"
    else
        echo -e "${YELLOW}⚠${NC} Module already exists: $MODULE_NAME"
    fi
}

# Function to create aggregate
create_aggregate() {
    
    AGGREGATE_NAME=$(yq ".domains[$1].modules[$2].aggregates[$3].name" "$CONFIG_FILE")
    echo ""
    echo "AGGREGATE: $AGGREGATE_NAME"
    AGGREGATE_PATH="$MODULE_PATH/aggregates/$AGGREGATE_NAME"

    if [ ! -d "$AGGREGATE_PATH" ]; then
        create_dir "$AGGREGATE_PATH"
        create_dir "$AGGREGATE_PATH/entities"
        create_dir "$AGGREGATE_PATH/value-objects"
        create_dir "$AGGREGATE_PATH/events"
        create_dir "$AGGREGATE_PATH/rules"
                
        echo -e "${GREEN}✓${NC} Created aggregate: $AGGREGATE_NAME"
    else
        echo -e "${YELLOW}⚠${NC} Aggregate already exists: $AGGREGATE_NAME"
    fi
}


echo -e "\n${YELLOW}[${DOMAIN_NAME} - APPLICATION LAYER]${NC}\n"

APPLICATION_PATH="$SRC_DIR/domain"

create_dir "$APPLICATION_PATH"
create_dir "$APPLICATION_PATH/shared"
create_dir "$APPLICATION_PATH/modules"
create_dir "$APPLICATION_PATH/ports"
create_dir "$APPLICATION_PATH/services"

# =====================================================
# MODULES
# =====================================================

MODULE_COUNT=$(yq ".domains[$DOMAIN_INDEX].modules | length" "$CONFIG_FILE")

for ((m=0; m<MODULE_COUNT; m++))
do
    create_application_module "$DOMAIN_INDEX" "$m"
done
