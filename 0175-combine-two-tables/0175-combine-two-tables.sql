# Write your MySQL query statement below
select s.firstName,s.lastName,c.city,c.state
from Person s
left join Address c
on s.personId=c.personId;