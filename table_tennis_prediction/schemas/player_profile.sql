create table if not exists player_profile_statistics (

    player_name text,
    player_surname text,
    country text,
    gender text,
    yob int,
    age int,
    style text,

    rank int,
    ranking_week text,
    career_best_rank int,

    events int,
    matches int,
    wins int,
    losses int,

    wtt_titles int,
    all_titles int,

    year_events int,
    year_matches int,
    year_wins int,
    year_losses int,

    games int,
    points int,

    win_rate float,
    win_loss_ratio float,

    -- Constraint
    constraint unique_player_profile unique (
        player_name,
        player_surname,
        country,
        yob,
        ranking_week
    )
);