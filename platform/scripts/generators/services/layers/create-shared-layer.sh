# ============================================
# SHARED LAYER
# ============================================

echo -e "\n${YELLOW}[SHARED LAYER]${NC}\n"

SHARED="$ROOT_DIR/src/shared"

create_dir "$SHARED"

create_dir "$SHARED/base"
create_dir "$SHARED/contracts"
create_dir "$SHARED/constants"
create_dir "$SHARED/types"
create_dir "$SHARED/utils"
create_dir "$SHARED/exceptions"
create_dir "$SHARED/localization"

# Optional
create_dir "$SHARED/results"
create_dir "$SHARED/extensions"
create_dir "$SHARED/guards"