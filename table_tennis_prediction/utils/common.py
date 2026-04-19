import logging
import os

import psycopg2
import yaml
from dotenv import load_dotenv


def read_yaml(path="configs/web_url_configs.yaml"):
    """
    Reads a YAML file and returns it as a dictionary

    Args:
        path (str): Path to the YAML file

    Returns:
        dict: Parsed YAML content
    """
    with open(path, "r", encoding="utf-8") as file:
        config = yaml.safe_load(file)

    return config


def setup_logger(name: str = __name__, level: str = "INFO") -> logging.Logger:
    """
    Creates and configures a logger

    Args:
        name (str): Logger name
        level (str): Logging level

    Returns:
        Logger: Configured logger instance
    """
    LEVELS = {
        "DEBUG": logging.DEBUG,
        "INFO": logging.INFO,
        "WARNING": logging.WARNING,
        "ERROR": logging.ERROR,
        "CRITICAL": logging.CRITICAL,
    }

    logger = logging.getLogger(name)
    logger.setLevel(LEVELS.get(level.upper(), logging.INFO))

    if not logger.handlers:
        handler = logging.StreamHandler()
        formatter = logging.Formatter(
            fmt="%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S",
        )
        handler.setFormatter(formatter)
        logger.addHandler(handler)

    return logger


logger = setup_logger(name="common", level="DEBUG")


def build_match_urls(config, tournament_key, match_type_key, stage_structure):
    """
    Builds match URLs from config and stage structure

    Args:
        config (dict): Configuration dictionary
        tournament_key (str): Tournament identifier key
        match_type_key (str): Match type key
        stage_structure (dict): Stage codes and match counts

    Returns:
        list: List of generated match URLs
    """

    base_url = config["wordworldtennis"]["wordworldtennis_web_url"]

    event_id = config["wordworldtennis"]["tournaments_event_ids"][tournament_key]
    match_type = config["wordworldtennis"]["match_types"][match_type_key]

    urls = []

    for stage_code, match_count in stage_structure.items():

        for i in range(1, match_count + 1):

            match_number = i * 100

            doc_code = f"{match_type}-----------" f"{stage_code}{match_number:06d}" f"----------"

            url = (
                f"{base_url}/PostMatchCenter?"
                f"eventId={event_id}&"
                f"docCode={doc_code}&"
                f"type=official"
            )

            urls.append(url)

    return urls


load_dotenv()
DB_CONNECTION_STRING = os.getenv("DB_CONNECTION_STRING")


def run_ddl_script(path: str):
    """
    Executes a SQL DDL script from a file

    Args:
        path (str): Path to SQL file

    Returns:
        None
    """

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
