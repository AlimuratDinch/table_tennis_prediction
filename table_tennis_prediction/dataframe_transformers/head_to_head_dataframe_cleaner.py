import re

import pandas as pd


class HeadToHeadDataFrameCleaner:
    """
    Cleans and structures head to head match dataframe
    """

    def __init__(self, df: pd.DataFrame):
        self.df = df.copy()

    def extract_year(self, text):
        """
        Extracts year from tournament text

        Args:
            text (str): Tournament name or text

        Returns:
            int or None: Extracted year
        """

        match = re.search(r"(20\d{2})", str(text))

        return int(match.group(1)) if match else None

    def split_name(self, full_name):
        """
        Splits full name into first and last name

        Args:
            full_name (str): Player full name

        Returns:
            tuple: first name, last name
        """

        parts = str(full_name).strip().split()

        if len(parts) == 1:
            return parts[0].capitalize(), ""

        return parts[0].capitalize(), " ".join(parts[1:]).capitalize()

    def clean(self):
        """
        Cleans and restructures dataframe

        Returns:
            DataFrame: Cleaned dataset
        """

        df = self.df.copy()

        df["year"] = df["tournament"].apply(self.extract_year)

        df[["player_name", "player_surname"]] = df["Player"].apply(
            lambda x: pd.Series(self.split_name(x))
        )

        df[["opponent_name", "opponent_surname"]] = df["Opponent"].apply(
            lambda x: pd.Series(self.split_name(x))
        )

        df.drop(columns=["Player", "Opponent"], inplace=True)

        df = self._clean_blocks(df)

        front_cols = [
            "match_id",
            "tournament",
            "year",
            "player_name",
            "player_surname",
            "opponent_name",
            "opponent_surname",
            "match_type",
            "tournament_stage",
            "match_result",
        ]

        return df[front_cols + [column for column in df.columns if column not in front_cols]]

    def _clean_blocks(self, df):
        """
        Cleans numeric and block-based feature columns

        Args:
            df (DataFrame): Input dataframe

        Returns:
            DataFrame: Cleaned dataframe
        """

        meta_cols = {
            "match_id",
            "tournament",
            "year",
            "player_name",
            "player_surname",
            "opponent_name",
            "opponent_surname",
            "match_type",
            "tournament_stage",
            "match_result",
        }

        df = df.replace(["-", "null", "None", ""], pd.NA)

        metric_cols = [
            column
            for column in df.columns
            if column not in meta_cols and (column.startswith("g") or column.startswith("match_"))
        ]

        blocks = {}

        for column in metric_cols:
            prefix = column.split("_")[0]
            blocks.setdefault(prefix, []).append(column)

        for _, cols in blocks.items():

            block = df[cols]

            block_numeric = block.apply(pd.to_numeric, errors="coerce")

            has_value = block_numeric.notna().any().any()

            if has_value:
                cleaned = block_numeric.fillna(0).astype("Int64")
            else:
                cleaned = pd.DataFrame(pd.NA, index=df.index, columns=cols)

            df[cols] = cleaned

        return df
