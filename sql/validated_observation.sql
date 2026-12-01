SELECT
    p.pool_id

FROM pool_cards p

LEFT JOIN deck_lists d
    ON p.card_name = d.card_name

    AND d.deck_type = 'player'

WHERE
    p.card_name = 'First Contact'

    AND d.card_name IS NULL;
