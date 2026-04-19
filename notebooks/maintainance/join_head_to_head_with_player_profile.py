# Head to Head + Player Profile Statistics Table
from notebooks.maintainance.tables_creation import run_ddl_script

HEAD_TO_HEAD_WITH_PLAYER_PROFILE_DDL_SCRIPT_PATH = (
    "table_tennis_prediction/schemas/head_to_head_with_player_profile_statistics.sql"
)
run_ddl_script(HEAD_TO_HEAD_WITH_PLAYER_PROFILE_DDL_SCRIPT_PATH)
