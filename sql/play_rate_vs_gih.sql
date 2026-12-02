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

play_rates AS (
    SELECT
        s.card_name,

        s.seen,

        COALESCE(
            p.played,
            0
        ) AS played,

        ROUND(
            (
                COALESCE(
                    p.played,
                    0
                )::numeric
                /
                NULLIF(
                    s.seen,
                    0
                )
            ) * 100,
            1
        ) AS play_rate_pct

    FROM seen_cards s

    LEFT JOIN played_cards p
        ON s.card_name = p.card_name
)

SELECT

    pr.card_name,

    pr.seen,

    pr.played,

    pr.play_rate_pct,

    ROUND(
        r.gih_wr::numeric,
        1
    ) AS gih_wr,

    ROUND(
        pr.play_rate_pct
        -
        r.gih_wr::numeric,
        1
    ) AS advisor_gap

FROM play_rates pr

INNER JOIN trk_ratings r
    ON pr.card_name = r.card_name

WHERE
    pr.seen >= 10

ORDER BY
    advisor_gap DESC;
