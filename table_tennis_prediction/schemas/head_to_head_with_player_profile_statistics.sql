DROP TABLE IF EXISTS public.head_to_head_with_player_profile_statistics;

CREATE TABLE public.head_to_head_with_player_profile_statistics AS
SELECT
    -- head_to_head_statistics
    h.match_id,
    h.tournament,
    h.year,
    h.player_name,
    h.player_surname,
    h.opponent_name,
    h.opponent_surname,

    -- player profile columns
    p.country,
    p.gender,
    p.yob,
    p.age,
    p.style,
    p.rank,
    p.ranking_week,
    p.career_best_rank,
    p.events,
    p.matches,
    p.wins,
    p.losses,
    p.wtt_titles,
    p.all_titles,
    p.year_events,
    p.year_matches,
    p.year_wins,
    p.year_losses,
    p.games,
    p.points,
    p.win_rate,
    p.win_loss_ratio,

    -- match metadata
    h.match_type,
    h.tournament_stage,

    -- G1
    h.g1_points_won,
    h.g1_points_won_on_own_serve,
    h.g1_points_won_on_opponent_serve,
    h.g1_biggest_lead,
    h.g1_greatest_deficit_overcome,
    h.g1_most_consecutive_won,

    -- G2
    h.g2_points_won,
    h.g2_points_won_on_own_serve,
    h.g2_points_won_on_opponent_serve,
    h.g2_biggest_lead,
    h.g2_greatest_deficit_overcome,
    h.g2_most_consecutive_won,

    -- G3
    h.g3_points_won,
    h.g3_points_won_on_own_serve,
    h.g3_points_won_on_opponent_serve,
    h.g3_biggest_lead,
    h.g3_greatest_deficit_overcome,
    h.g3_most_consecutive_won,

    -- G4
    h.g4_points_won,
    h.g4_points_won_on_own_serve,
    h.g4_points_won_on_opponent_serve,
    h.g4_biggest_lead,
    h.g4_greatest_deficit_overcome,
    h.g4_most_consecutive_won,

    -- G5
    h.g5_points_won,
    h.g5_points_won_on_own_serve,
    h.g5_points_won_on_opponent_serve,
    h.g5_biggest_lead,
    h.g5_greatest_deficit_overcome,
    h.g5_most_consecutive_won,

    -- G6
    h.g6_points_won,
    h.g6_points_won_on_own_serve,
    h.g6_points_won_on_opponent_serve,
    h.g6_biggest_lead,
    h.g6_greatest_deficit_overcome,
    h.g6_most_consecutive_won,

    -- G7
    h.g7_points_won,
    h.g7_points_won_on_own_serve,
    h.g7_points_won_on_opponent_serve,
    h.g7_biggest_lead,
    h.g7_greatest_deficit_overcome,
    h.g7_most_consecutive_won,

    -- match aggregates
    h.match_points_won,
    h.match_points_won_on_own_serve,
    h.match_points_won_on_opponent_serve,
    h.match_biggest_lead,
    h.match_greatest_deficit_overcome,
    h.match_most_consecutive_won,
    h.match_result

FROM public.head_to_head_statistics h
LEFT JOIN public.player_profile_statistics p
    ON (
        (LOWER(TRIM(h.player_name)) = LOWER(TRIM(p.player_name))
     AND LOWER(TRIM(h.player_surname)) = LOWER(TRIM(p.player_surname)))
        OR
        (LOWER(TRIM(h.player_name)) = LOWER(TRIM(p.player_surname))
     AND LOWER(TRIM(h.player_surname)) = LOWER(TRIM(p.player_name)))
    );