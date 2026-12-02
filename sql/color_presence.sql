SELECT

    cm.colors,

    COUNT(*) AS card_count

FROM deck_lists dl

JOIN card_metadata cm
    ON dl.card_name = cm.card_name

WHERE
    dl.deck_type = 'player'

    AND cm.colors IS NOT NULL

    AND cm.colors <> ''

GROUP BY cm.colors

ORDER BY card_count DESC;
