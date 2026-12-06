# Write your MySQL query statement below
select s.name as Employee
from Employee s
join Employee e
on e.id=s.managerId 
where s.salary>e.salary;