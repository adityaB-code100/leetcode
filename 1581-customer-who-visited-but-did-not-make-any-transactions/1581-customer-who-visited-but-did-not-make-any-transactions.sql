SELECT
    c.customer_id,
    COUNT(c.visit_id) AS count_no_trans
FROM Visits c
WHERE c.visit_id NOT IN (
    SELECT visit_id
    FROM Transactions
)
GROUP BY c.customer_id
ORDER BY c.customer_id;