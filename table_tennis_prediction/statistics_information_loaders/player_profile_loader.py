from table_tennis_prediction.statistics_information_loaders.base.base_loader import \
    BaseLoader


class PlayerProfileLoader(BaseLoader):
    """
    Loader for player profile statistics table
    """

    TABLE_NAME = "player_profile_statistics"
    CONFLICT_CONSTRAINT = "unique_player_profile"
