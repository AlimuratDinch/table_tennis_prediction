from table_tennis_prediction.utils.common import run_ddl_script

# Head to Head Statistics Table
UPDATE_NULL_VALUES_WITH_0_DDL_SCRIPT_PATH = (
    "table_tennis_prediction/data_recon_scripts/update_null_values_with_0.sql"
)

run_ddl_script(UPDATE_NULL_VALUES_WITH_0_DDL_SCRIPT_PATH)

# Construct Full Match Stats
CONSTRUCT_FULL_MATCH_STATS_DDL_SCRIPT_PATH = (
    "table_tennis_prediction/data_recon_scripts/construct_full_match_stats.sql"
)
run_ddl_script(CONSTRUCT_FULL_MATCH_STATS_DDL_SCRIPT_PATH)
