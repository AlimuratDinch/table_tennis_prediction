from table_tennis_prediction.statistics_information_loaders.base.base_loader import \
    BaseLoader


class HeadToHeadLoader(BaseLoader):
    """
    Loader for head to head statistics table
    """

    TABLE_NAME = "head_to_head_statistics"
    CONFLICT_CONSTRAINT = "unique_match"
