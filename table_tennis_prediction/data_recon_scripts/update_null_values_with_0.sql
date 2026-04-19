UPDATE public.head_to_head_statistics
SET
    g1_points_won = COALESCE(g1_points_won, 0),
    g1_points_won_on_own_serve = COALESCE(g1_points_won_on_own_serve, 0),
    g1_points_won_on_opponent_serve = COALESCE(g1_points_won_on_opponent_serve, 0),
    g1_biggest_lead = COALESCE(g1_biggest_lead, 0),
    g1_greatest_deficit_overcome = COALESCE(g1_greatest_deficit_overcome, 0),
    g1_most_consecutive_won = COALESCE(g1_most_consecutive_won, 0),

    g2_points_won = COALESCE(g2_points_won, 0),
    g2_points_won_on_own_serve = COALESCE(g2_points_won_on_own_serve, 0),
    g2_points_won_on_opponent_serve = COALESCE(g2_points_won_on_opponent_serve, 0),
    g2_biggest_lead = COALESCE(g2_biggest_lead, 0),
    g2_greatest_deficit_overcome = COALESCE(g2_greatest_deficit_overcome, 0),
    g2_most_consecutive_won = COALESCE(g2_most_consecutive_won, 0),

    g3_points_won = COALESCE(g3_points_won, 0),
    g3_points_won_on_own_serve = COALESCE(g3_points_won_on_own_serve, 0),
    g3_points_won_on_opponent_serve = COALESCE(g3_points_won_on_opponent_serve, 0),
    g3_biggest_lead = COALESCE(g3_biggest_lead, 0),
    g3_greatest_deficit_overcome = COALESCE(g3_greatest_deficit_overcome, 0),
    g3_most_consecutive_won = COALESCE(g3_most_consecutive_won, 0);
UPDATE public.head_to_head_statistics
SET
    g4_points_won_on_own_serve = COALESCE(g4_points_won_on_own_serve, 0),
    g4_points_won_on_opponent_serve = COALESCE(g4_points_won_on_opponent_serve, 0),
    g4_biggest_lead = COALESCE(g4_biggest_lead, 0),
    g4_greatest_deficit_overcome = COALESCE(g4_greatest_deficit_overcome, 0),
    g4_most_consecutive_won = COALESCE(g4_most_consecutive_won, 0)
WHERE g4_points_won IS NOT NULL;
UPDATE public.head_to_head_statistics
SET
    g5_points_won_on_own_serve = COALESCE(g5_points_won_on_own_serve, 0),
    g5_points_won_on_opponent_serve = COALESCE(g5_points_won_on_opponent_serve, 0),
    g5_biggest_lead = COALESCE(g5_biggest_lead, 0),
    g5_greatest_deficit_overcome = COALESCE(g5_greatest_deficit_overcome, 0),
    g5_most_consecutive_won = COALESCE(g5_most_consecutive_won, 0)
WHERE g5_points_won IS NOT NULL;

UPDATE public.head_to_head_statistics
SET
    g6_points_won_on_own_serve = COALESCE(g6_points_won_on_own_serve, 0),
    g6_points_won_on_opponent_serve = COALESCE(g6_points_won_on_opponent_serve, 0),
    g6_biggest_lead = COALESCE(g6_biggest_lead, 0),
    g6_greatest_deficit_overcome = COALESCE(g6_greatest_deficit_overcome, 0),
    g6_most_consecutive_won = COALESCE(g6_most_consecutive_won, 0)
WHERE g6_points_won IS NOT NULL;

UPDATE public.head_to_head_statistics
SET
    g7_points_won_on_own_serve = COALESCE(g7_points_won_on_own_serve, 0),
    g7_points_won_on_opponent_serve = COALESCE(g7_points_won_on_opponent_serve, 0),
    g7_biggest_lead = COALESCE(g7_biggest_lead, 0),
    g7_greatest_deficit_overcome = COALESCE(g7_greatest_deficit_overcome, 0),
    g7_most_consecutive_won = COALESCE(g7_most_consecutive_won, 0)
WHERE g7_points_won IS NOT NULL;