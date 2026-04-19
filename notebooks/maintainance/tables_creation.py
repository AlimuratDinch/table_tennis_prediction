import os

import psycopg2
from dotenv import load_dotenv

from table_tennis_prediction.utils.common import setup_logger

load_dotenv()

logger = setup_logger(name="tables_creation", level="DEBUG")

DB_CONNECTION_STRING = os.getenv("DB_CONNECTION_STRING")


def run_ddl_script(path: str):
    with open(path, "r") as f:
        sql = f.read()

    logger.info(f"Running DDL script: {path}")

    try:
        conn = psycopg2.connect(DB_CONNECTION_STRING)
        cur = conn.cursor()
        cur.execute(sql)
        conn.commit()
        cur.close()
        conn.close()
        logger.info("DDL script executed successfully.")
    except Exception as e:
        logger.error(f"Failed to execute DDL script: {e}")
        raise


# Head to Head Statistics Table
HEAD_TO_HEAD_DDL_SCRIPT_PATH = (
    "table_tennis_prediction/schemas/head_to_head_statistics.sql"
)

run_ddl_script(HEAD_TO_HEAD_DDL_SCRIPT_PATH)

# Player Profile Table
PLAYER_PROFILE_DDL_SCRIPT_PATH = "table_tennis_prediction/schemas/player_profile.sql"
run_ddl_script(PLAYER_PROFILE_DDL_SCRIPT_PATH)

# Head to Head + Player Profile Statistics Table
HEAD_TO_HEAD_WITH_PLAYER_PROFILE_DDL_SCRIPT_PATH = (
    "table_tennis_prediction/schemas/head_to_head_with_player_profile_statistics.sql"
)
run_ddl_script(HEAD_TO_HEAD_WITH_PLAYER_PROFILE_DDL_SCRIPT_PATH)
