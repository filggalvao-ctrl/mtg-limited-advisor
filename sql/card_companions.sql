WITH target_decks AS (

    SELECT DISTINCT
        deck_event_id

    FROM deck_lists

    WHERE
        deck_type = 'player'
        AND card_name = 'Pattern Buffer Preservation'

)

SELECT

    dl.card_name,

    COUNT(*) AS together_count

FROM deck_lists dl

INNER JOIN target_decks td
    ON dl.deck_event_id = td.deck_event_id

WHERE

    dl.deck_type = 'player'

    AND

    dl.card_name <> 'Pattern Buffer Preservation'

GROUP BY dl.card_name

ORDER BY together_count DESC,
         dl.card_name;
