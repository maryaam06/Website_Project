-- Chart 3: which real emails were wrongly reported?
SELECT e.subject,
       COUNT(*) AS answers,
       ROUND(100.0 * SUM(a.choice = 'report') / COUNT(*), 1) AS percent_reported
FROM answers a
JOIN emails e ON a.email_id = e.id
WHERE e.is_scam = 0
GROUP BY e.id
ORDER BY percent_reported DESC;
