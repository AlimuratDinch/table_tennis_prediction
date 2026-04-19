import pandas as pd


class PlayerProfileDataFrameCleaner:
    """
    Cleans and structures player profile dataframe
    """

    def __init__(self, df: pd.DataFrame):
        self.df = df.copy()

    def split_name(self, full_name: str):
        """
        Splits full name into first name and surname

        Args:
            full_name (str): Player full name

        Returns:
            tuple: first name, surname
        """

        parts = str(full_name).strip().split()

        if len(parts) == 0:
            return "", ""

        if len(parts) == 1:
            return parts[0].capitalize(), ""

        surname = parts[0].capitalize()
        first_name = " ".join(parts[1:]).capitalize()

        return first_name, surname

    def clean_text(self, text):
        """
        Cleans raw text values

        Args:
            text: Input value
        """

        return str(text).strip() if pd.notnull(text) else None

    def clean(self):
        """
        Cleans and restructures player profile dataframe

        Returns:
            DataFrame: Cleaned dataset
        """

        # Normalize name column first
        self.df["name"] = self.df["name"].apply(self.clean_text)

        # Split into player_name and player_surname
        self.df[["player_name", "player_surname"]] = self.df["name"].apply(
            lambda x: pd.Series(self.split_name(x))
        )

        self.df.drop(columns=["name"], inplace=True)

        # Reorder columns
        cols_front = [
            "player_name",
            "player_surname",
            "country",
            "gender",
            "yob",
            "age",
            "style",
            "rank",
            "ranking_week",
            "career_best_rank",
        ]

        other_cols = [column for column in self.df.columns if column not in cols_front]

        self.df = self.df[cols_front + other_cols]

        return self.df
