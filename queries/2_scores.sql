-- Chart 2: each finished player's score. Average the score column for the average score.
SELECT a.player_id,
       SUM((e.is_scam = 1 AND a.choice = 'report')
        OR (e.is_scam = 0 AND a.choice = 'safe')) AS score
FROM answers a
JOIN emails e ON a.email_id = e.id
GROUP BY a.player_id
HAVING COUNT(*) = (SELECT COUNT(*) FROM emails)   -- leave out unfinished games
ORDER BY score DESC;
