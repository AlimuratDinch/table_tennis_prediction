UPDATE public.head_to_head_statistics
SET

-- Sum all stats from Game 1 to Game 7, treating NULLs as 0
match_points_won =
    COALESCE(g1_points_won, 0) +
    COALESCE(g2_points_won, 0) +
    COALESCE(g3_points_won, 0) +
    COALESCE(g4_points_won, 0) +
    COALESCE(g5_points_won, 0) +
    COALESCE(g6_points_won, 0) +
    COALESCE(g7_points_won, 0),


match_points_won_on_own_serve =
    COALESCE(g1_points_won_on_own_serve, 0) +
    COALESCE(g2_points_won_on_own_serve, 0) +
    COALESCE(g3_points_won_on_own_serve, 0) +
    COALESCE(g4_points_won_on_own_serve, 0) +
    COALESCE(g5_points_won_on_own_serve, 0) +
    COALESCE(g6_points_won_on_own_serve, 0) +
    COALESCE(g7_points_won_on_own_serve, 0),


match_points_won_on_opponent_serve =
    COALESCE(g1_points_won_on_opponent_serve, 0) +
    COALESCE(g2_points_won_on_opponent_serve, 0) +
    COALESCE(g3_points_won_on_opponent_serve, 0) +
    COALESCE(g4_points_won_on_opponent_serve, 0) +
    COALESCE(g5_points_won_on_opponent_serve, 0) +
    COALESCE(g6_points_won_on_opponent_serve, 0) +
    COALESCE(g7_points_won_on_opponent_serve, 0),


-- Take the biggest lead from games
match_biggest_lead =
    GREATEST(
        COALESCE(g1_biggest_lead, 0),
        COALESCE(g2_biggest_lead, 0),
        COALESCE(g3_biggest_lead, 0),
        COALESCE(g4_biggest_lead, 0),
        COALESCE(g5_biggest_lead, 0),
        COALESCE(g6_biggest_lead, 0),
        COALESCE(g7_biggest_lead, 0)
    ),


match_greatest_deficit_overcome =
    GREATEST(
        COALESCE(g1_greatest_deficit_overcome, 0),
        COALESCE(g2_greatest_deficit_overcome, 0),
        COALESCE(g3_greatest_deficit_overcome, 0),
        COALESCE(g4_greatest_deficit_overcome, 0),
        COALESCE(g5_greatest_deficit_overcome, 0),
        COALESCE(g6_greatest_deficit_overcome, 0),
        COALESCE(g7_greatest_deficit_overcome, 0)
    ),


match_most_consecutive_won =
    GREATEST(
        COALESCE(g1_most_consecutive_won, 0),
        COALESCE(g2_most_consecutive_won, 0),
        COALESCE(g3_most_consecutive_won, 0),
        COALESCE(g4_most_consecutive_won, 0),
        COALESCE(g5_most_consecutive_won, 0),
        COALESCE(g6_most_consecutive_won, 0),
        COALESCE(g7_most_consecutive_won, 0)
    )
WHERE match_points_won IS NULL;


UPDATE public.head_to_head_statistics
SET
match_points_won_on_own_serve = COALESCE(match_points_won_on_own_serve, 0),
match_points_won_on_opponent_serve = COALESCE(match_points_won_on_opponent_serve, 0),
match_biggest_lead = COALESCE(match_biggest_lead, 0),
match_greatest_deficit_overcome = COALESCE(match_greatest_deficit_overcome, 0),
match_most_consecutive_won = COALESCE(match_most_consecutive_won, 0);

WITH game_results AS (
    SELECT
        t.*,

        -- Compare each game vs opponent
        CASE WHEN t.g1_points_won > o.g1_points_won THEN 1 ELSE 0 END +
        CASE WHEN t.g2_points_won > o.g2_points_won THEN 1 ELSE 0 END +
        CASE WHEN t.g3_points_won > o.g3_points_won THEN 1 ELSE 0 END +
        CASE WHEN t.g4_points_won > o.g4_points_won THEN 1 ELSE 0 END +
        CASE WHEN t.g5_points_won > o.g5_points_won THEN 1 ELSE 0 END +
        CASE WHEN t.g6_points_won > o.g6_points_won THEN 1 ELSE 0 END +
        CASE WHEN t.g7_points_won > o.g7_points_won THEN 1 ELSE 0 END
        AS games_won

    FROM public.head_to_head_statistics t
    JOIN public.head_to_head_statistics o
        ON t.match_id = o.match_id
        AND t.player_name = o.opponent_name
),

ranked AS (
    SELECT *,
           ROW_NUMBER() OVER (
               PARTITION BY match_id
               ORDER BY games_won DESC
           ) AS rn
    FROM game_results
)

UPDATE public.head_to_head_statistics t
SET match_result = CASE WHEN r.rn = 1 THEN 'Win' ELSE 'Loss' END
FROM ranked r
WHERE t.match_id = r.match_id
  AND t.player_name = r.player_name;
