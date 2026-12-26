-- Chart 1: which trick fooled the most people?
SELECT e.trick,
       COUNT(*) AS answers,
       ROUND(100.0 * SUM(a.choice = 'safe') / COUNT(*), 1) AS percent_fooled
FROM answers a
JOIN emails e ON a.email_id = e.id
WHERE e.is_scam = 1
GROUP BY e.trick
ORDER BY percent_fooled DESC;
