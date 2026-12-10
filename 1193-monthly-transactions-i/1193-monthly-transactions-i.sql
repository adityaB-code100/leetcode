SELECT
    DATE_FORMAT(trans_date, '%Y-%m') AS month,
    country,
    COUNT(*) AS trans_count,
    SUM(CASE
        WHEN state = 'approved' THEN 1
        ELSE 0
    END) AS approved_count,
    sum(amount) as trans_total_amount,
    sum(
        CASE 
        WHEN state='approved' then amount
        ELSE 0
END
    ) as approved_total_amount 
FROM Transactions
GROUP BY month, country;