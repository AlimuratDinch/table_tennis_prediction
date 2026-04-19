import os

import pandas as pd
import psycopg2
import psycopg2.extras
from dotenv import load_dotenv

from table_tennis_prediction.utils.common import setup_logger

load_dotenv()

logger = setup_logger(name="base_loader", level="INFO")


class BaseLoader:
    """
    Base class for loading data into database tables
    """

    TABLE_NAME = None
    CONFLICT_CONSTRAINT = None

    def __init__(self):
        self.connection_string = os.getenv("DB_CONNECTION_STRING")

    def _get_connection(self):
        """
        Creates a database connection

        Returns:
            connection: psycopg2 connection object
        """

        return psycopg2.connect(self.connection_string)

    def clean_dataframe(self, df):
        """
        Cleans dataframe before database insertion

        Args:
            df (DataFrame): Input dataframe

        Returns:
            DataFrame: Cleaned dataframe
        """

        df = df.replace("-", None)
        df = df.where(pd.notnull(df), None)
        return df

    def load(self, df):
        """
        Loads dataframe into database table

        Args:
            df (DataFrame): Data to load

        Returns:
            None
        """

        if df is None or df.empty:
            logger.warning("DataFrame is empty, nothing to load.")
            return

        if not self.TABLE_NAME or not self.CONFLICT_CONSTRAINT:
            raise ValueError("TABLE_NAME and CONFLICT_CONSTRAINT must be set in child class.")

        # Clean DataFrame
        df = self.clean_dataframe(df)

        records = df.to_dict(orient="records")
        columns = list(df.columns)

        insert_query = f"""
            INSERT INTO {self.TABLE_NAME} ({', '.join(columns)})
            VALUES %s
            ON CONFLICT ON CONSTRAINT {self.CONFLICT_CONSTRAINT} DO NOTHING
        """

        logger.info(f"Loading {len(records)} records into '{self.TABLE_NAME}'...")

        try:
            conn = self._get_connection()
            cur = conn.cursor()

            values = [tuple(record.get(col) for col in columns) for record in records]

            psycopg2.extras.execute_values(cur, insert_query, values)
            conn.commit()
            cur.close()
            conn.close()

            logger.info(f"Successfully loaded {len(records)} records.")

        except Exception as e:
            logger.error(f"Failed to load records: {e}")
            raise
