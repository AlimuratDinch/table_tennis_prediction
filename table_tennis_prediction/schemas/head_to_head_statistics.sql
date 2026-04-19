create table if not exists head_to_head_statistics (
    match_id uuid,
    tournament text,
    year int,

    player_name text,
    player_surname text,
    opponent_name text,
    opponent_surname text,
    match_type text,
    tournament_stage text,

    g1_points_won int,
    g1_points_won_on_own_serve int,
    g1_points_won_on_opponent_serve int,
    g1_biggest_lead int,
    g1_greatest_deficit_overcome int,
    g1_most_consecutive_won int,

    g2_points_won int,
    g2_points_won_on_own_serve int,
    g2_points_won_on_opponent_serve int,
    g2_biggest_lead int,
    g2_greatest_deficit_overcome int,
    g2_most_consecutive_won int,

    g3_points_won int,
    g3_points_won_on_own_serve int,
    g3_points_won_on_opponent_serve int,
    g3_biggest_lead int,
    g3_greatest_deficit_overcome int,
    g3_most_consecutive_won int,

    g4_points_won int,
    g4_points_won_on_own_serve int,
    g4_points_won_on_opponent_serve int,
    g4_biggest_lead int,
    g4_greatest_deficit_overcome int,
    g4_most_consecutive_won int,

    g5_points_won int,
    g5_points_won_on_own_serve int,
    g5_points_won_on_opponent_serve int,
    g5_biggest_lead int,
    g5_greatest_deficit_overcome int,
    g5_most_consecutive_won int,

    g6_points_won int,
    g6_points_won_on_own_serve int,
    g6_points_won_on_opponent_serve int,
    g6_biggest_lead int,
    g6_greatest_deficit_overcome int,
    g6_most_consecutive_won int,

    g7_points_won int,
    g7_points_won_on_own_serve int,
    g7_points_won_on_opponent_serve int,
    g7_biggest_lead int,
    g7_greatest_deficit_overcome int,
    g7_most_consecutive_won int,

    match_points_won int,
    match_points_won_on_own_serve int,
    match_points_won_on_opponent_serve int,
    match_biggest_lead int,
    match_greatest_deficit_overcome int,
    match_most_consecutive_won int,

    match_result text,

    -- Constraint
    CONSTRAINT unique_match UNIQUE (tournament, year, player_name, player_surname, opponent_name, opponent_surname, match_type, tournament_stage)
);