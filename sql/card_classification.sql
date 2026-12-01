WITH seen_cards AS (
    SELECT
        card_name,
        COUNT(DISTINCT pool_id) AS seen
    FROM pool_cards
    GROUP BY card_name
),

played_cards AS (
    SELECT
        card_name,
        COUNT(DISTINCT deck_event_id) AS played
    FROM deck_lists
    WHERE deck_type = 'player'
    GROUP BY card_name
),

card_stats AS (
    SELECT
        s.card_name,
        s.seen,
        COALESCE(p.played, 0) AS played,
        ROUND(
            (
                COALESCE(p.played, 0)::numeric
                /
                NULLIF(s.seen, 0)
            ) * 100,
            1
        ) AS play_rate_pct
    FROM seen_cards s
    LEFT JOIN played_cards p
        ON s.card_name = p.card_name
)

SELECT
    card_name,
    seen,
    played,
    play_rate_pct,

    CASE

        WHEN seen < 10
        THEN 'Insufficient Data'

        WHEN play_rate_pct >= 80
        THEN 'Always Play'

        WHEN play_rate_pct >= 60
        THEN 'Usually Play'

        WHEN play_rate_pct >= 40
        THEN 'Context Dependent'

        ELSE 'Rarely Play'

    END AS classification

FROM card_stats

WHERE seen >= 5

ORDER BY
    play_rate_pct DESC,
    played DESC;
