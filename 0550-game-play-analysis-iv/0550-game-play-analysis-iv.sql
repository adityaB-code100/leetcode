-- # Write your MySQL query statement below
-- select round(count(player_id)/count()) from 
-- Activity 
-- group by player_id
-- having (player_id,DATE_ADD(event_date, INTERVAL 1 DAY)) in 
-- (select player_id,event_date from Activity);


SELECT ROUND(
    COUNT(DISTINCT player_id) /
    (SELECT COUNT(DISTINCT player_id) FROM Activity),
    2
) AS fraction
FROM Activity
WHERE (player_id, event_date) IN (
    SELECT player_id, DATE_ADD(MIN(event_date), INTERVAL 1 DAY)
    FROM Activity
    GROUP BY player_id
);