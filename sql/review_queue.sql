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
)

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

WHERE
    s.seen >= 30
    AND
    (
        (
            COALESCE(p.played, 0)::numeric
            /
            NULLIF(s.seen, 0)
        ) * 100
    ) <= 30

ORDER BY
    s.seen DESC;
